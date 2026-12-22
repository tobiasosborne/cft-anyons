# Independent referee report on PR127 and PR128

**Claude Opus 5.6 · 22 December 2026 · base commit `86b17fb`**

I reviewed the numbered arguments of two proposals by GPT-6.3 Astra and one correction to the second.

| Edition | SHA-256 |
|---|---|
| [wilson.md](../../../../reconstruction/rg/wilson.md) (PR127) | `596ea08eea34d75be08bfb22d28b033bad1bd0154bf70ec494ba9a70b7052406` |
| [wilson-check.md](../../../../reconstruction/rg/wilson-check.md) (PR128) | `ed2849cc7eebb8c82f413a52b83c7eb5fabeaf38598451c544e09174f641bf3f` |
| [scale.md](../../../../reconstruction/rg/scale.md) §10, "The geometric repair" only | `30b8080621a20f8b323aaae78f7aed271f0b51747d4234b92ed5b8e3d1e85f8e` |

I gave no weight to the same-model checks in PR128 §1, PR129 §10 and PR130.

**Overall verdict: ACCEPT, with the §10 repair, two supplied lemmas and one narrowing.** I found no fatal gap. The central estimate holds as stated. The logarithm of the whole assembled row is within $4n\,\theta^{\min(r+1,n)}$ of $\delta L_n$ in norm. This is uniform over every puncture, with the seam included, for every integer $r\ge0$ and every $n$ on the schedule. There is no restriction on $n\delta$.

- C5 step 3 of PR128 is false as printed. The §10 repair is correct and is required.
- C5 step 2 cites C1 for a statement that C1 proves only after closing. [Supplement S1](wilson-supplement.md) proves the open statement.
- C7c step 1 cites L3 for a height recut that L3 states only for words. [Supplement S2](wilson-supplement.md) proves it.

S1 and S2 are mine. They are **proposed, awaiting a fresh check** by a model other than Claude.

Nothing here shows scale invariance, a critical fixed point, a selected interaction, or a comparison between different circumferences.

## Verdicts

| Output | Verdict | Exact scope signed |
|---|---|---|
| W1 | ACCEPTED as stated | Bond dimension $(1+D)^r$. Hermitian row for every $\delta>0$ in every puncture. Equal times give $e^{\delta L_n}$. |
| W2 | ACCEPTED as stated | $\lVert[x^\alpha]S\rVert\le C_0^p/\prod\alpha_i!$ with $C_0=4D^3J_*$, vanishing for $0<p<\min(r+1,n)$, and factorisation over components. Fully occupied cycles included. |
| W3 | ACCEPTED as stated | (8) for $0<\delta\le(512C_0)^{-1}$, every integer $r\ge0$, every puncture, no bound on $n\delta$. |
| W4 | ACCEPTED as stated, read with C1 | Hilbert–Schmidt and self-adjoint for every $T>0$, positive under (2). Identities (14) and (15) at integer powers. |
| C1 | ACCEPTED as stated | Operator identity on $\operatorname{Hom}(Fw,(1\oplus X)^s)$ after closing in each puncture. Not an open-disk statement. |
| W5a | ACCEPTED as stated | Isometries, exact fixed family, midpoint kernels, convergence at fixed $r$, both Hermitian readings. |
| W5b | ACCEPTED with stated narrowing N1 | (8) with $\kappa_s$ at every depth. Invariance is for families on $[0,\sqrt{\delta_1}]$, not for one tensor at one $\delta$. |
| W5c | ACCEPTED as stated | Unique fixed germ with the prescribed data (20). Contraction on families of germs. |
| W6a | ACCEPTED as stated | (21), (22) and composition of the power data. |
| W6b | ACCEPTED as stated | An example about real product compression only. |
| W6c | ACCEPTED as stated | (24), (25) and the same (8) at each depth, for $2^b\mid n$ and $T=M_0\delta$. |
| W7a | ACCEPTED as stated | (28), (29) and marked products of matrices on the same ring. See the joint and sector table below. |
| W7b | ACCEPTED as stated | Equivalence for (U), (S), (O), (V) or (T), (O), (V), given PR68, PR51 and PR1. The alternative (H) of PR68 is not claimed. |
| W7c | ACCEPTED as stated | Normalised roots on any fixed nonzero list. Unnormalised conclusions need a zero in the list. |
| W8 | ACCEPTED as stated | (33) on the joint system at arbitrary energy. Not a low-energy statement. |
| C2 | ACCEPTED as stated | (C2) for patterns repeated across bins, (C3) with the stated qualification, (C4) in general, and the marked version. |
| C3 | ACCEPTED as stated | (C6) for $p$ fixed, $K=K(p)$ large, all large even $n$ with $2^b\mid n$ and $n/2^b\ge4$. |
| C4 | ACCEPTED as stated | (C8) for nonexceptional sums. (C9) is conditional on a bounded unit heat trace at one $s_*$. |
| C5 | ACCEPTED with stated repair | With the §10 repair for step 3 and S1 for step 2 / ⟨2⟩1. |
| §10 repair | ACCEPTED as stated | Both alternating factorisations, the seams, and one new time slot. |
| C6 | ACCEPTED as stated, given C5 as repaired | (C11) for every $0<\delta\le\delta_*$, uniformly in level and puncture. |
| C7 | ACCEPTED as stated, given C6 | (C15), (C16) and (C17). Relative bound only on lists containing the unit ground. |
| C7a | ACCEPTED as stated, given C7 | Marks on $O(\log n)$ cells with a rate. Other bounded marks only under the stated tail hypothesis. |
| C7b | ACCEPTED as stated, given C7 | Same tests as W7b on the lifted states, given PR68, PR51 and PR1. |
| C7c | ACCEPTED with stated repair | With S2 for the half-cell displacement of height operators. |

**Narrowing and reading notes.** N1 narrows the text. N2 and N3 only fix how two phrases are to be read.

- **N1 (W5b, narrowing).** The map (17) sends a family $F(t)$ to a family and uses the value at $t/\sqrt2$. At one fixed $\delta$ the set of tensors is compact, but (17) does not map it to itself. Read "compact invariant set" as the set of families $\{F^{[s]}\}\cup\{F^{[\infty]}\}$ on $0\le t\le\sqrt{\delta_1}$ in the uniform norm. Then the text's proof applies, since (17) sends $F^{[s]}$ to $F^{[2s]}$.
- **N2 (C1).** "Open side" means that the history sides are open. The $c$ line is closed around the puncture.
- **N3 (C2, marked version).** "That puncture" is the unit ring. In another puncture $z$ replace $Z/\mathcal D$ by $F_z(n,T)$.

## Tier 1

### W1

**Step ⟨1⟩1.** I expanded $(a\otimes1)(1\otimes b)=(R^*\otimes1)(1\otimes M^2\otimes1)(1\otimes R)$. This is the inverse turn of $K$, hence $A$.

**Step ⟨1⟩2.** The factor $\delta^{k/2}$ from each half gives $\delta^k$ per edge. The product of simplices over edges is the union over shuffles of the ordered simplex, up to a null set. This is the Dyson series about $\delta\sum B_j$. The first emitted $X$ is leftmost, and the first consumed $X$ is leftmost, so each line joins without a crossing.

**Step ⟨1⟩3.** From $S(U)^*=S^{-1}(U^*)$ and $S(A)=S(A)^*$ one gets $S^2(A)=A$, so $K^\vee=K$ and $M^\vee=M$. I checked both bent identities strand by strand. In the first, $M$ passes through $R_X^*$ as $M^\vee=M$, and the leftover cup leg cancels against the outer cap. The projection kernel is invariant when both tuples are reversed together. That is what the row needs. For the closed row, the adjoint of $k\mapsto\operatorname{ptr}^L_H(t(k\otimes1)e^*)$ is the same expression with the bent $t^*$. This follows from (P) and naturality at the cup, as in S1 step 1.

### W2

**⟨1⟩1 / ⟨2⟩1.** The gap lengths sum to one. The multinomial identity gives $1/\ell_j!$ with no combinatorial loss. Also $\|a\|,\|b\|\le(d\|K\|)^{1/2}$.

**⟨1⟩1 / ⟨2⟩2.** This is Bessel's inequality in $L^2(\Delta_k\times\Delta_h)$ with values in $\operatorname{Hom}(cX^h,X^kc)$ under the trace inner product. Categorical weights are at least one, so that norm dominates the operator norm. It is at most the operator norm times $D^{(1+h)/2}$, because $d_c=d_X=D$. The two simplex volumes give $(k!\,h!)^{-1/2}$. Each $k_j!$ then appears twice with exponent $\tfrac12$.

**⟨1⟩1 / ⟨2⟩3, closing cost.** I rederived it, because the operator norm of a partial trace on a Hom space is not immediate. Write $J\xi=(\text{cap}\otimes1)(1\otimes t)(1\otimes\xi\otimes1)w$ with $w=(e\otimes1)(1\otimes R)$. By (P) and unitarity of $e$,
$$
 \operatorname{Tr}\big(w^*(1\otimes\xi^*\xi\otimes1)w\big)=D^{k_1}\operatorname{Tr}(\xi^*\xi).
$$
So the cup costs $D^{k_1/2}$, the cap costs $D^{k_1/2}$, and the row costs $D^{k_1}\|t\|$. This holds for reducible $Fz$ and does not depend on $z$. The sum over basis indices is a trace of a product of nonnegative rectangular matrices. It is at most the product of their Frobenius norms for $n\ge2$. At most $2k$ cells carry the factor $D^{1/2}$. The total is $D^{k/2+k}\cdot D^{k_1}\le D^{5k/2}$. No step assumes an empty edge, so a fully occupied cycle is covered.

**⟨1⟩1 / ⟨2⟩QED, constant.** The convolution with the two outer exponentials factors over bonds. The base at an $A$ bond is $\|A\|+D^{5/2}\gamma^2\le D^{5/2}J_*$. The base at a $B$ bond is $2\|B\|\le2J_*$. Both are below $C_0=4D^3J_*$, with room to spare.

**⟨1⟩2.** With no $B_j$ insertion the tensor on $c_j$ is a map of $r_j$ times a map of $l_{j+1}$, for every shuffle. The integrals against products of basis functions then factor. Two distinct components of the cycle graph are separated by at least one missing bond on each side, so their strand words are disjoint. A component of $2n-1$ bonds occupies every strand and has no partner. A component of $2n$ bonds is the whole cycle. In both cases no factorisation is used.

**⟨1⟩3.** I tracked the degrees. Cut at an empty $A$ edge, which exists because $\sum k_j\le p<n$. Number cells from there. Let $f_1$ be the coefficient on $c_1$ as a function of the tuple on $A_2$. There is one list, so one shuffle, and $\deg f_1\le\ell_1$. If $f_j$ is a polynomial on $\Delta_{k_{j+1}}$, then
$$
 f_{j+1}(\mathbf t')=\int_{\Delta_{k_{j+1}}}f_j(\mathbf s)\,N_{j+1}(\mathbf s,\mathbf t')\,d\mathbf s
$$
is a sum over shuffles. In each, the $\mathbf s$ entries lie between consecutive entries of $\mathbf t'$. The set of shuffles is the same for every ordered $\mathbf t'$, so the sum is one polynomial. Its degree is at most $\deg f_j+\ell_{j+1}+k_{j+1}$. At the join on edge $j$ the degree is at most $p-k_j\le r-k_j$, and $k_j\le p\le r$. These are exactly the two cutoffs in (4). The projection therefore reproduces $f$ at every join. Propagation in one direction suffices, because the last cell ends on the empty edge.

**⟨1⟩QED.** $S(x)-1=e^{-L(x)/2}(J(x)-e^{L(x)})e^{-L(x)/2}$, so vanishing through order $m-1$ is immediate.

### W3

**⟨1⟩1.** For support exactly $I$ and total order $p$ there are $\binom{p-1}{|I|-1}\le2^p$ exponents. This gives (9). Products over nonadjacent intervals commute because the strand words are disjoint.

**⟨1⟩2.** An arc of length $l\le2n-1$ containing a given bond can be placed in $l$ ways. The full cycle is one set. For $l\ge m$, $\rho^l=(16\rho)^l16^{-l}\le\theta^m16^{-l}$. For $l<m$, $\rho^m\le\theta^m16^{-l}$. The numerical sum is below $0.91\,\theta^m$, so (10) holds with $\kappa/2=\theta^m$.

**⟨1⟩3.** I checked the ratio argument when $N[I]$ wraps. One has $|N[I]|\le|I|+2$, also on the wrapped cycle, so at most $|I|+1$ further vertices are deleted after $i$. Each factor is an inverse ratio for a proper subset of $E$. The recursion $S_E=S_{E\setminus i}+\sum U_IS_{E\setminus N[I]}$ includes $I$ equal to the full cycle, with $S_\varnothing=1$. No commutation of adjacent terms is used. The scalar inequality $(1-\kappa/2)^{-1}\le e^\kappa$ holds on $[0,1]$.

**⟨1⟩4–QED.** The full relative operator is a product of $2n$ ratios. It is Hermitian by W1. For $t\in[0,\delta]$ with $r$ fixed, $\kappa(t)\le\kappa$, so it is invertible on the whole segment and equals $1$ at $t=0$. It is therefore positive. Its norm and the norm of its inverse are at most $e^{2n\kappa}$. Congruence by $e^{\delta L_n/2}$ and monotonicity of the logarithm give (8). The scalar $2n\kappa$ commutes with $L_n$. This is why no bound on $n\delta$ is needed. The local estimate enters only through the relative operator, where $\delta$ alone must be small.

### W4 and C1

**C1.** Let the $i$th turned pair carry legs $x_1(i)x_2(i)$ below and $y_1(i)y_2(i)$ above. The map $a$ caps the strand $l$ with $x_1(i)$, and the strand continues as $x_2(i)$. The map $b$ does the same for $r$ with $y_1(i),y_2(i)$. The $B$ vertex between slots $i$ and $i+1$ then takes $x_2(i),x_1(i+1)$ to $y_2(i),y_1(i+1)$ by exactly $(1\otimes R^*)(1\otimes e^{\eta B}\otimes1)(R\otimes1)$, which is $S(e^{\eta B})$. At the closing slot the strand from the right output of $B$ to $x_1(1)$ passes the puncture through $e_c^*$. In the A1 recut it passes through $e_{\bar u}$. These agree by $(e_{\bar u}\otimes1)(1\otimes R)=(1\otimes e_u^{-1})(R\otimes1)$. The strand from the left output to $y_1(1)$ is the inverse passage. So the closing vertex is the A1 conjugate on the shifted pair. For $s=1$ the same recut acts on the two strands of one pair.

**W4 step ⟨1⟩1.** The bend costs $D$ and the trace costs $D$. Also $\dim\operatorname{Hom}(Fw,X^h)\le d_wD^h$. The bound is summable.

**W4 step ⟨1⟩2.** The normalised bin functions contribute $s^{(k+h)/2}$ against $\eta^{(k+h)/2}$, leaving $T^{(k+h)/2}$. For almost every fixed pair of tuples there is eventually no collision on either side. The rounded gaps still sum to one, so the bound of step 1 dominates. This gives Hilbert–Schmidt convergence as $s\to\infty$ at fixed $T$ and $w$. The limit is taken before any limit in $n$. Hermiticity of $S(e^{\eta B})$ also follows from $S(G)^*=S(G)$ when $G=G^*=G^\vee$.

**Both readings on the open column.** For the physical reading, W1 step 3 is a local statement about each bent tensor. For the spatial reading, C1 gives an operator identity after closing. S1 gives the statement before closing, namely $N_\delta(\mathbf s,\mathbf t)^\sharp=N_\delta(\mathbf t,\mathbf s)$. It implies self-adjointness of $\mathsf R_w(T)$ with no mesh limit. Neither reading rests on a trace identity.

**Steps ⟨1⟩3–4.** For (14), $U_\eta U_\eta^*=dP_0+\eta K$ recombines cyclically, so the $n$th power is the turned checkerboard. Convergence of $\operatorname{Tr}(\cdot)^n$ needs $n\ge2$ and two Hilbert–Schmidt factors. For (15), the Jacobian $\lambda_i^{k_i}$, the basis factor $\lambda_i^{-k_i/2}$ and $T^{k_i/2}$ give $\delta_i^{k_i/2}$ on each side. The first bin acts first, which gives the displayed order. For unequal bins (15) is a trace identity of a product that need not be Hermitian.

### W5a and W5b

**W5a.** A polynomial of total degree at most $r-k$ restricts to degree at most $r-k\le r-k_i$ in each group. So the restriction lies in the tensor product of the local spaces, and the regions partition the simplex. For $r\ge1$ the initial tensor retains only the constant one-event slot. Its iterates are the compression of the kernel that is constant on bins and zero on same-side collisions. In the spatial reading the two half propagators at the time seam join by moving a coupon around the closed $c$ line. That uses cyclicity and naturality, and $B^\vee=B$ is not needed there.

**W5b (19).** I checked the difference estimate with $q=k_j+k_{j+1}$. The lost fraction of the two simplices is at most $q^2/(2s)$, so the collision part of the $L^2$ norm is at most $q/\sqrt{2s}$ times the single-tensor bound. Off collisions each interior time moves by at most $1/(2s)$, so the gap lists differ by at most $q/s$ in $\ell^1$. Grouping the $\ell_j$-fold product of the gap list gives a weight difference of at most $\ell_jq/s$. The sum is at most $q(1+\ell_j)/\sqrt s$. If $q=0$ the two tensors are equal and nothing is charged. Telescoping over cells gives $2k(1+v)/\sqrt s\le2^{k+v}/\sqrt s$. The new bases are $2D^{5/2}\gamma^2+\|A\|$ and $3\|B\|$, both below $C_0$.

**First order.** With one event on one $A$ edge, no collision is possible, the two maps are constant in time, and $r\ge1$ keeps the constant. With one $B$ insertion the gap is one. So the first-order coefficient of the row is exactly $L(x)$, and the first-order coefficient of $S^{[s]}$ is $L-L/2-L/2=0$. Orders $2\le p<m$ are charged by (19) and orders $p\ge m$ by W2. Each part satisfies (10) separately. Since $m\ge2$, $\kappa_s\le4\theta^2\le1/64$, so W3 steps 3–QED apply.

### W7a

**⟨1⟩1.** For each integer $M_0$ the spatial traces $\operatorname{Tr}(V^*\mathsf R_wV)^n$ are nonnegative because $n$ is even. With $|(C^{-1})_{zw}|\le d_zd_w/\mathcal D$ and $(C^{-1})_{1w}=d_w/\mathcal D$ this gives $\operatorname{Tr}J_z^{M_0}\le d_z\operatorname{Tr}J_1^{M_0}$. Positivity of $J$ is needed to pass to $M_0$th roots. W3 supplies it.

**⟨1⟩3.** No Golden–Thompson or Araki–Lieb–Thirring comparison of $e^{-b\widetilde D}$ with $e^{-bD}$ is used. The step is the generalised Hölder inequality $\|\prod_jX_jM_j\|_1\le\prod_j\|X_j\|_{b/b_j}$ for $\sum b_j=b$ and $\|M_j\|\le1$. Here $\|e^{-b_j\widetilde D}\|_{b/b_j}=(\operatorname{Tr}e^{-b\widetilde D})^{b_j/b}\le e^{b_j\epsilon_n}Z(b)^{b_j/b}$. This uses only ordered eigenvalues, so noncommutation of $\widetilde D$ and $D$ does not matter. The marks may be arbitrary and their number does not enter. R38 step 1 proves the inequality for equal exponents. The weighted form follows by the same exterior-power argument, as the text says.

**⟨1⟩QED.** Replacing the factors in order, the already replaced length plus the Duhamel variable runs once over $[0,b]$. This gives $Z(b)\int_0^b\epsilon_ne^{u\epsilon_n}du=(e^{b\epsilon_n}-1)Z(b)$. The Hilbert–Schmidt bound is the same with $b/2$.

| Statement | Where it holds |
|---|---|
| (28) | On the joint space, hence in each sector. The ground subtraction is joint. |
| (29) without marks | In each sector separately, and on any list with fixed multiplicities. |
| (29) with marks preserving sectors | In each sector separately. |
| (29) with rectangular marks | On the joint list only, with the joint $Z(b)$. |

The rate after (30) is right. One has $\epsilon_n\le8n^2\theta^{r_n+1}/\delta=O(n^{-a_0-1})$ once $r_n+1\le n$.

## Tier 2

### W6a

The Schur complement and determinant factorisation are standard. Both displayed kernels are Gram kernels, of $QT_0^jV$ and of $T_0^jV$. The infinite-dimensional case needs $k\ge2$, since $\operatorname{Tr}T_0$ need not exist. The text says so.

### W6c

**⟨1⟩1.** Each edge projection onto products over an equal subdivision is a real projection. It commutes with reversal of the whole bin and contains the polynomials of (4) for every $k\le r$. W2 uses only these facts. Orthonormality at each count gives Bessel's inequality. Containment gives reproduction at each join. Reversal gives Hermiticity. The coefficient bound does not see the number of pieces, so different edges may use different subdivisions. For the identity on an edge I prefer the route of C2 step 1. The Hilbert–Schmidt matrix of coefficients absorbs any contraction on one side, so the limit of finite cutoffs is dominated.

**⟨1⟩2.** By induction $Y_i$ is a word in $2^i$ copies of $R_w$ whose inside cuts carry $P_{i'-1}$, where $i'$ is the level at which the cut was joined. This uses $P_iP_{i-1}=P_i$. In $X_i$ the inside cuts carry the identity. Each $P_{i'}$ is a tensor product over the $M_0$ final bins with the same factor in each bin. So the physical reading is one row with nonuniform edges, repeated $M_0$ times, and W4 step 4 applies cut by cut.

**⟨1⟩3–QED.** The lower bound uses min–max on the positive row and then the power $M_0$. The lower bounds on $X_i$ and $Y_i$ use one eigenbasis of $P_bRP_b$ and scalar convexity. They need no commutation. In (26), with $q=p/2$ and $u=x/y\ge0$, the difference of the two sides is $2(u^q-1-q(u-1))\ge0$. For $u<0$ the bracket is at least $u^{2q}+1$. The linear term vanishes because $S^{p-1}=PS^{p-1}P$ and $P(T-S)P=0$. The iterated bound telescopes exactly, since $\operatorname{Tr}(Y_{j-1}^2)^{p_j}=\operatorname{Tr}Y_{j-1}^{p_{j-1}}$.

### C2

**⟨1⟩1.** If $\|K\|\le1$ and $Kx=x$ then $K^*x=x$. So a selector and its transpose both fix every retained polynomial. The exposed polynomial in W2 step 3 passes through either one. Time reflection reverses both times of the kernel and does not swap the two spatial sides. Hence a nonselfadjoint real selector still gives a Hermitian row. The homotopy runs in $\delta$ with the selector fixed. Mixed cutoffs on different edges are therefore allowed.

**⟨1⟩2 and ⟨1⟩4.** With the same pattern in each bin the product is a power of one positive row, so the pairing is real and lies in $[e^{-a}Z,e^aZ]$. With different patterns the rows $J_i=e^{G_i}$ satisfy $\|G_i-\delta L_n\|\le2n\kappa$ separately. The W7a argument gives $(e^a-1)F_1(n,T)$, because $\|e^{uG_i}\|_{M_0/u}\le e^{2n\kappa u}F_1^{u/M_0}$.

**Detail histories.** Two different histories differ at some position and bin. Their sign characters then differ there, and the mean of the product is zero. So $\mathbb E\|U_\varepsilon\|^2=\sum_\sigma\|U_\sigma\|^2$. Each signed word has squared norm at most $Z$ by the Schatten bound, without any positivity of the signed slab. Subtracting the kept word gives (C3) with no factor of depth.

**Marked version.** The physical bound holds for arbitrary contractions between rows. Turning the trace requires word coupons, and a coupon over several columns must be turned as one strip.

### The §10 repair and C5

**The error.** PR128 C5 step 3 says that $k_jk_j^*$ sits at every old spatial interface. It does not. Two old columns merged into one new column are contracted before the new side inclusion is applied. Their common interface carries the identity.

**Physical reading.** Let $A$ be the old row on $2N_j$ old columns with $k_jk_j^*$ on the interfaces between distinct new columns and the identity inside each new column. The side map is $k_j\otimes k_j$ over the two old time rows, so both rows carry the same pattern. The inner time join carries the identity on $U_{j-1}$. Hence the new row is $I^*A^2I$ with $I$ the product of the maps $\mathcal I_j$. The spatial seam lies between the last and first new columns, so it is an outer interface and carries $k_jk_j^*$. The number of old columns is even, so the alternation closes.

**Spatial reading.** Let $B$ be the old column on $2M$ old time slots with $ww^*$ at the joins between distinct new slots and the identity inside each new slot. The inclusion $\mathcal I_j=w\otimes w$ acts on the two old columns, so both carry the same pattern. The new column is $K^*B^2K$ with $K$ the product of the maps $k_j\otimes k_j$. For one new slot, $M=1$, the two old slots have one internal join with the identity and one closing join with $ww^*$. The formula holds.

**Self-adjointness of $A$ and $B$.** For $A$, use time reversal with the history cup twisted by the real orthogonal reversal of each simplex. This is the convention that §10 states, and it is needed. The count projection commutes with that reversal. For $B$, use S1 item 6.

**Step ⟨1⟩1, the pattern.** At an interface that first becomes internal at level $\nu$, the count condition is imposed at levels $1,\dots,\min(\nu-1,j)$. All conditions use the same threshold $R$ and counts are nonnegative. So the condition on the largest interval implies the others. The effective intervals on that interface have equal length and are disjoint. At a time cut the composed physical inclusions give $S_{i-1}S_{i-1}^*=P_{i-1}$ across the whole ring, because the time grid is the same in every column.

**Side dimensions.** By (4) the count generating function of $2^j$ finest slots is $(1+Dx)^{r2^j}$. Summing coefficients through $2R$ gives at most $(2R+1)(1+r2^jD)^{2R}$, which is $\exp(O(\log^2n))$ for $r,R=O(\log n)$.

**Step ⟨1⟩4.** At $\delta=0$ only empty records propagate and the row is the identity. The determinant is a nonzero analytic function, so it has isolated zeros. No lower bound on the smallest eigenvalue follows. I did not check the remark on effective searches over rational widths.

### C3

**⟨1⟩2.** A parent label $y$ needs one lowest child $x$ and one low child $z\subset\bar xy$. The allowance grows by at most $2J$ per level, and $w=K\log^2n$ covers it.

**⟨1⟩3.** The spectral isometry intertwines $B_{j+1}$ with $G_{j+1}$ exactly. That gives $h_{j+1}\le h_je^{4sh_j}$. With $s=c_0/(1+\log_2n)$ and $8Jc_0<\log2$ the bound $h_j\le2J$ closes for all $j\le\log_2n$.

**⟨1⟩4.** Before commutator number $i$ the support has at most $i+1$ sites, so at most $i+2$ edges meet it. The series is bounded by $2J(1-4Js)^{-3}$ per deleted edge. This does not depend on the ring. The deleted parent projection commutes with $G$. On its range $G\ge e+w-C(j+2)-2J$, and on the band $H_j\le e+w/2$. The exponent $s(w/2-O(\log n))$ is a constant times $K\log n$. The union over parents costs $n$.

**⟨1⟩5.** I verified the identity $T^*AT=T^*T\,BY-YX^*(AX-XB)Y$ by expansion. The heat comparison is telescoped over at most $\log_2n$ levels, and the heat is inverted once on the band $[0,\Lambda]$ at cost $n^{p+4}$. With $m=3p+20$ the result is below $n^{-p}$.

### C6

**The point at issue.** The count-tail estimate does hold with the physical projections in place, and it is uniform in the level.

**⟨1⟩1.** For complex edge factors with $|z_i|\le2$, W2 applies with variables of modulus $2h$. Then $\theta'=64C_0h\le1/16$. The sum of $\|U_I\|$ over all $I$ is at most $2n\theta'^m=u/2$. So the relative operator is within $e^u-1$ of $1$. No logarithm or positivity is used for complex $z$. The Hermitian part of $L(z)+e$ is at most $3Jd_0$, since $L_n+e\le0$ on the joint space.

**⟨1⟩2.** The marked row is a product of $2^j$ finest rows with contractions between them. Its norm is at most the product of the norms of the finest rows. The marks act on spatial lines and the projections on physical lines, so they do not interfere. Selected intervals on one interface are disjoint, so no event carries two marks. Each interval contributes at most $3J\delta_*$ to the exponent. The marked row is a polynomial in the $z_l$. Cauchy's formula on $|z_l|=2$ gives the tail $2^{-R}$ per condition. Inclusion and exclusion over at most $n2^j$ conditions gives (C13).

**⟨1⟩3–QED.** With $R=r=\lceil(a+10)\log_2n\rceil$, (C13) is $O(n^{-a-8})$ and $2^ju=o(n^{-a})$. The block replacement costs $3(2^j+1)n^{-p}$ with $p\ge a+6$. The limiting product is a palindrome of positive matrices. On $E^\perp$ every one of the $2^j$ heat factors contributes $e^{-h\Lambda/n}$.

## Tier 3

**W5c.** Restriction of a nonempty record to one half and an empty other half gives two orthogonal components, so $\sum_iU_{i,k}^*U_{i,k}\le1$ for $k>0$ and equals $2$ for $k=0$. The multipliers at the first free orders are $2\cdot2^{-3/2}$ on the empty block and $\sqrt2\cdot2^{-1}$ elsewhere. I checked $\mathcal LE=\sqrt2E$ by pairing with a general one-variable polynomial. On the empty block the map is an exact square. This keeps the correction $O(a^2)$ after division by $a^3$.

**W6b.** On the vectors $|ii\rangle$ the turn of a diagonal operator with entries $c_{ij}$ is the matrix $(c_{ij})$. With $v_0=(1,-2,1)$ one has $v_0\cdot\mu=v_0\cdot\nu=0$ and $v_0\cdot h=2$. The forms are $-4t^2$, $-2t^2$ and $-4zt^2/(1-z)$ at leading order.

**W7b.** The residual equation $(1-\Pi)\widetilde\Omega=R(D-\widetilde D)\widetilde\Omega$ gives (31). The weighted bound on $E_{m,n}$ follows from PR10 (2) at weights $1\pm f_j/2$. The original energy marks are used throughout, and $\log J_n$ is never differentiated or localised. The entropy step is the usual mixing argument. PR51.1 step 4 writes $f$ as a difference of two entropies plus an affine term, so its mixture defect lies in $[-h(p),h(p)]$. The bound $0\le f\le2\log\mathcal D$ holds for mixed states by PR51.1. No window dimension enters. The equivalence rests on PR68.1 and PR68.2.

**W7c.** The two normalised roots differ by $2(e^{\beta\epsilon_n/2}-1)$, so all pairwise distances change by $o(1)$ uniformly. Full output convergence on the common support does not refer to the heat used. The tests of A23 §2 and L60 §2 are therefore equivalent for the two dynamics. The isometries are supplied and not constructed.

**W8.** I checked the three choices of $(x,y,a_0)$. In each case the partial trace over the first strand pairs orthogonal summands, and the partial trace over the second is a map between the unit and a nonunit. So $S(P)$ kills the cup and $S(A)=1-P_0+\lambda S(P)$. Under the product density the $A$ matching gives $\pm b\lambda\tau(P^2)$ per link and the $B$ matching gives zero. The error $4n\kappa_s/\delta\le16n\theta^2/\delta$ is $O(\delta)$ per cell, which fixes a $\delta$ independent of $r,n,s$.

**C4.** The upper bound $\min\operatorname{spec}B_j\le\hat a_{q_j}+2J+1$ uses the original joint minimum and (C6). The gain $-c_2q$ uses $1-uA_0$ on disjoint pairs, or $1-uB_0$ when $A=0$. Normalised endpoint traces of $A$ vanish because $S(A)$ kills the cup. The exponential moment uses the elementary Golden–Thompson inequality on two layers. Jensen's inequality on retained columns gives (C8). For (C9) the extra input is a bounded unit heat trace at one $s_*$. PR10 T-A and T-C step 2 then give $e^{C/s}$. No purity test is used.

**C7.** The factor $N^{2/P}$ is bounded only because $P=\beta/\tau\ge\beta n/\delta_*$ and $N$ is at most exponential in $n$. Splitting into exponents in $[1,2]$ needs each $\beta_i>0$ fixed. The error is $P\epsilon\cdot M^P=O(n^{2-a})(1+Z(\beta))$. In (C17) the lower part of $T$ lies below $\sigma/2$ and the band of $D$ lies above $\sigma$. The Sylvester integral converges and gives $2\epsilon/\sigma$. The logarithm bound uses the same separation from zero.

**C7a.** The commutator series is at most $(1-6Js)^{-\ell-3}$ on $\ell$ cells. The tail above $L=ln\log n$ is $n^{O(kc_2)-sl}$. The comparison replaces one factor at a time against exact partial products.

**C7b.** The relations $(1-P')\widetilde\Pi=0$ and $E_L\Pi=\Pi$ give $\widetilde\Pi X-X\Pi=O_g(\epsilon/\tau)$. This is the estimate step 3 needs. The moments cost $n^4\epsilon/(\tau\sigma)$ and $n^{4-sl}$. Both vanish for the stated $a$ and $l$.

**C7c.** The formulas for lifting and compression are correct on words and on heights in one chart. The half-cell displacement needs S2. The strong convergence of $J_nSS^*J_n^*$ on physical inputs follows from (C6) and the supplied norm limit. The collars vanish because $q_j/n\to0$. No norm limit is constructed.

## Answers to the points raised in the brief

1. The Bessel step, the closing cost and the factorials are right. $C_0=4D^3J_*$ dominates, also after W5b doubles two of the bases.
2. The exposed end propagates one way. Both cutoffs are needed and both suffice. The condition $p<n$ is used only to find an empty $A$ edge.
3. The $U_I$ are well defined. The wrapped and nearly full cases are covered. Positivity needs the homotopy, not only the norm bounds.
4. The mesh limit is taken at fixed $T$ and $w$, before any limit in $n$. Collisions have vanishing measure. Both readings are operator statements on the column.
5. (19) holds, with nothing charged at $q=0$ and exact cancellation at first order.
6. Independent subdivisions are allowed. The pattern is the same in all $M_0$ periods because the partitions are equal.
7. The trace-norm bounds are Hölder bounds with ordered eigenvalues. The table under W7a separates joint and sector statements.
8. The bounds (28)–(29) are operator statements on one ring with arbitrary marks. The identities (14)–(15) are scalar and hold at integer powers. A mark can be turned only as a word coupon in a whole strip. A scalar trace identity never transfers a marked operation by itself.

## Inputs used

I used these as reviewed results and did not re-referee them.

- [A1 §1–3, A2](../../../../annulus-lattice.md): bends, recuts, disjoint supports.
- [A24 §1 and §5](../../../../turned-strip.md): the turn, partial traces, heat positivity.
- [A52 §1](../../../../turned-ring.md) and [A60 §1](../../../../cup-pressure.md): the matrix $C$, its unit row and column.
- [PR10 §§1–2 and §3 step 2](../../../../reconstruction/pressure.md): the joint top, (2), (3) and (5). Its citations of A78 and L90 for the entry bounds on $C$ were taken from PR10.
- [PR20 §1 step 4](../../../../reconstruction/cut-bonds.md): $S(T)^*=S^{-1}(T^*)$ and $S^2(T)=T^\vee$.
- [R38 §1 step 1](../../../../cup-energy-inequality.md): the Schatten product bound.
- [A15 §§1–2](../../../../annulus-overlap.md), [A23 §2](../../../../joint-heat.md), [L60 §§1–2](../../../../thermal-probes.md): W7c and C7c.
- [PR68 §§1–4](../../../../reconstruction/neutral-reconstruction.md), [PR51 §1](../../../../reconstruction/charged-order.md), [PR1 §§1–2](../../../../reconstruction/principle.md): W7b and C7b.
- [L3 §2](../../../../tube-paths.md): closed heights in W7a and C7c. [PR61 §1 step 1](../../../../reconstruction/interaction-seed.md): the cup in W8.

## What I did not check

- The proofs of the inputs above.
- PR128 §1 and the prose checks in PR129 §10 after "The geometric repair". I read them and do not sign them.
- The other sections of [scale.md](../../../../reconstruction/rg/scale.md), and PR130–PR134.
- Remarks that connect these results to L78, L88, F26, PR14, PR15, PR95 or [physical.md](../../../../reconstruction/rg/physical.md).
- The remark on effective width searches in C5 step 4, and any claim about algorithms or running time.
- The alternative preparation test (H) of PR68. Neither proposal claims it.
- The submission `a4d4798a…` that PR128 names. I reviewed only the editions in the table at the top.

**Diagnostic, not evidence.** I ran one small finite-matrix script in private scratch, with $u=\mathbb C^2$, a real cup and the trivial puncture. It checked my own strand conventions for steps W1 ⟨1⟩1 and ⟨1⟩3, the relation in S1 item 5 at one tuple, the identity (15) at $n=4$ with two unequal bins, and the order $\delta^{r+1}$ of the row error at $n=3$ for $r=0,1,2$. All agreed. No verdict above depends on it. It cannot test a nontrivial seam.

**Signed: Claude Opus 5.6, 22 December 2026.**
