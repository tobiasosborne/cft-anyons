# Can the doubled charged transfer be read on one ordinary height chain?

*23 December 2026. Working proposal by GPT-6.3 Astra for independent review. AC-T, finite lift. Based on repository revision* `fbf3debe0a4cf489d2a5d8efd1f6b31b2844fc76`*. No claim of novelty or acceptance.*

**Problem.** The trace $\sum_p Z_p(n,m)^2$ is the trace of the doubled transfer acting on the sum of the matrix algebras of the punctures. This observation is also in the proposed descent note by Opus, DS7(ii). We need more than the trace. We need an ordinary finite site, a positive self-turned face there, a local lift of a charged coupon, and an inequality for the neutral part of every local effect. We prove the formulas with all seam labels retained. No use is made of DS7 as a theorem.

## 1. Inputs and paths

Let $\mathcal C$ be any nontrivial unitary fusion category. Suppress the unitary associators and use standard cups $R_D:1\to\bar D D$ as in A1 §1. The dimension is $d_D$ and $\operatorname{tr}$ is the unnormalised spherical trace. Put $\mathcal D=\sum_a d_a^2$ over ordinary simple representatives. For each simple $p$ of the unitary centre write $a_p$ for its underlying object and $e_{a,p}:a_p a\to a a_p$ for its crossing. The letter $u$ is symmetrically self-dual with the same standard cup in both orientations. Let $F\in\operatorname{End}(uu)$ satisfy $F\ge0$, $S(F)=F$. Use the checkerboard and cell translations of PR151 VR0(iv), and $Y=uu$ with $1\subset Y$ generating. Set $K_p(W)=\operatorname{Hom}(a_p,W)$ with the spherical trace scalar product and $K_{p,n}=K_p(u^{2n})$.

The target of the lift at size $n$ is
$$
 \mathcal L_n=\bigoplus_p K_{p,n}\otimes\overline{K_{p,n}},\qquad
 \mathcal T_n=\bigoplus_p T_{p,n}\otimes\overline{T_{p,n}} .
$$
Here the overline on a Hilbert space, vector or matrix denotes complex conjugation. A bar on a categorical word denotes its dual. Ordinary operator traces are denoted by $\operatorname{Tr}$.

**Imported identities.** A1 §§1–3 for bends, partial traces and seam moves. L3 §2 items 1–3 and §3, the fusion-trace lemma and its mirror. In particular for any $X,D$, with $k\in K_p(X)$ and $l\in K_p(D)$, the unitary onto $\bigoplus_a\operatorname{Hom}(D a,a X)$ is
$$
 k\otimes\bar l\ \longmapsto\
 \left(\sqrt{\frac{d_a d_p}{\mathcal D}}\,
 (1_a\otimes k)e_{a,p}(l^*\otimes1_a)\right)_a.
 \tag{1}
$$
This is L3 with $\psi=\sqrt{d_p}\,l^*$. A54.2 and A70.1 fix the convention for placing a charged coupon at the start of the right word.

**Paths.** The right action of a pair of words $(X,D)$ on a height $a$ means
$$
 a\triangleleft(X,D)=\bar D\,a X.
$$
Applying $(X',D')$ next gives $\overline{DD'}\,a\, XX'$ by the nested dual convention. The one-edge Hilbert space is
$$
 V=\bigoplus_{a,b} V_{ab},\qquad V_{ab}=\operatorname{Hom}(b,u a u),\qquad
 \alpha^*\beta=\langle\alpha,\beta\rangle1_b\ \text{in } V_{ab}.
$$
More generally an edge for $(X,D)$ from $a$ to $b$ belongs to $\operatorname{Hom}(b,\bar D a X)$. Concatenate two compatible edges $\alpha,\beta$ by $(1_{\bar D'}\otimes\alpha\otimes1_{X'})\beta$. An ordinary closed path of $s$ edges is a tensor of composable edges in $V^{\otimes s}$ with final height equal to the initial one. Use the span of these tensors, with orthonormal edge bases, as the closed path subspace.

**Output AT1.** There is a unitary
$$
 J_{X,D}:\ \bigoplus_p K_p(X)\otimes\overline{K_p(D)}
 \ \longrightarrow\ \bigoplus_a\operatorname{Hom}(a,\bar D a X).
$$
For $X=D=u^s$ its target identifies with the closed path subspace. Under this identification the following hold.

1. The action $s^\vee\otimes1_a\otimes t$ at the heights, for $t\in\operatorname{End}(X)$ and $s\in\operatorname{End}(D)$, acts by $(k,\bar l)\mapsto(t k,\overline{s^* l})$. The same statement holds on a segment with the corresponding identity paddings.
2. Cyclically moving the first pair of letters to the end of a normalised closed path acts by the two A1 moves $L_u\otimes\overline{L_u}$. Here a pair consists of the first letter of each of the two words. In particular the two copies have the same ordering of physical sites, and the crossing of the second copy is complex conjugated on the Hilbert space.

**⟨1⟩1.** The unitary is
$$
 J_{X,D}(k\otimes\bar l)_a=\sqrt{d_a d_p/\mathcal D}\;
 (1_{\bar D a}\otimes k)(1_{\bar D}\otimes e_{a,p})(l^\flat\otimes1_a),
 \qquad l^\flat=(1_{\bar D}\otimes l^*)R_D .
 \tag{2}
$$

**Proof.** Bend (1) with $R_D$. This is isometric by A1 §1 (P) and onto by the zigzags. For the path description the iterated products of orthonormal edge bases are orthonormal isometries on their simple source with the morphism inner product before the trace is taken, by successive simple resolutions. On closed paths divide the resulting path isometry by $\sqrt{d_a}$ to get the orthonormal basis for the trace inner product. The action of the two words in item 1 now follows by postcomposition and by A1 §1 (T) at $R_D$. For a segment use the same path concatenation with the exterior edges.

**⟨1⟩2.** A cycle move of an edge $(u,1)$ at the front acts by $L_u$ on $k$ and leaves $l$ unchanged.

**Proof.** Unbend the entire left word. The recut in the unbent coordinates is L3 §2 item 3, with seam $D$. In bent coordinates the isometry $\gamma:b\to a u$ on the first right edge is removed by $\gamma^*$ and appended on the source side with the factor $\sqrt{d_a/d_b}$. This is exactly cyclic permutation on the normalised paths of ⟨1⟩1.

**⟨1⟩3.** A cycle move of a front edge $(1,u)$ leaves $k$ unchanged and takes $l$ to $L_u l$.

> **⟨2⟩1.** Write $D=u D'$. The move on the bent coordinates $g_a:a\to\bar D' u a X$ is
> $$
> g'_b=\sum_{a,\alpha:b\to u a}\sqrt{d_a/d_b}
> (1_{u\bar D'}\otimes\alpha^*\otimes1_X)(1_u\otimes g_a)\alpha ,
> $$
> with $\alpha$ in orthonormal isometry bases.
>
> **Proof.** A closed path beginning with $\alpha$ has the form $(1_{\bar D'}\otimes\alpha\otimes1_X)g$ for the remaining isometry $g:a\to\bar D' b X$. The formula removes the first edge by orthogonality and appends it on the other side. The scalar adjusts the norm as in ⟨1⟩1.
>
> **⟨2⟩2.** On (2) the moved formula has the same form with $l^\flat$ replaced by
> $$
> B=\operatorname{ptr}^R_u\big((1_{u\bar D'}\otimes e_{u,p}^*)(1_u\otimes l^\flat)\big)
> \quad\text{in }\operatorname{Hom}(1,u\bar D' a_p).
> $$
>
> **Proof.** Use $(\alpha^*\otimes1_{a_p})(1_u\otimes e_{a,p})=e_{b,p}(1_{a_p}\otimes\alpha^*)(e_{u,p}^*\otimes1_a)$ by naturality and multiplicativity. After removing the target factor $\sqrt{d_b d_p/\mathcal D}$ the weights are $d_a/d_b$. Apply the mirror fusion-trace identity of L3 §3 at $b$ to the remaining sum, which has the form $\sum_{a,\alpha}(d_a/d_b)(1\otimes\alpha^*)(K\otimes1_a)\alpha$ for $K=(1_{u\bar D'}\otimes e_{u,p}^*)(1_u\otimes l^\flat)$. This gives $B\otimes1_b$.
>
> **⟨2⟩3.** $B=(L_u l)^\flat$.
>
> **Proof.** In the partial trace use
> $$
> (1_{a_p}\otimes R^*)(e_{u,p}^*\otimes1_u)
> =(R^*\otimes1_{a_p})(1_u\otimes e_{u,p})
> $$
> by naturality at $R^*$ and multiplicativity. Expand $R_D=(1_{\bar D'}\otimes R\otimes1_{D'})R_{D'}$. The result is
> $$
> (1_{u\bar D'}\otimes L^*) (1_u\otimes R_{D'}\otimes1_u)R,\qquad
> L^*=(R^*\otimes1_{a_p})(1_u\otimes e_{u,p})
>       (1_u\otimes l^*\otimes1_u)(R\otimes1_{D'u}).
> $$
> By the partial trace expression $L_u l=\operatorname{ptr}^L_u((l\otimes1_u)e_{u,p}^*)$ of L3 §3 item 3, this is precisely $(L_u l)^\flat$.
>
> **⟨2⟩4. QED.** Combine ⟨2⟩1–3.

**⟨1⟩4. QED.** Split a front edge $(u,u)$ into $(1,u)$ followed by $(u,1)$ using an isometry resolution of $u a$. The concatenated basis is an orthonormal basis of the original edge space, so the two cycle moves recombine to the desired one. Apply ⟨1⟩2–3. This proves both items of AT1.

## 2. A self-turned scalar face

**Inputs.** Keep AT1. Set $r_a=R\otimes1_a\otimes R:a\to uu a uu$. For $\alpha:a\leadsto b$ define
$$
 \alpha^\natural=\sqrt{\frac{d_a}{d_b}}\,(1_u\otimes\alpha^*\otimes1_u)r_a.
$$
Use the cup $\sum_\alpha\alpha\otimes\alpha^\natural$ of $V$ over an orthonormal edge basis. On paths $\alpha:a\leadsto b$, $\beta:b\leadsto c$, $\delta:a\leadsto d$, $\gamma:d\leadsto c$ write $P_{\alpha\beta}=(1_u\otimes\alpha\otimes1_u)\beta$. Define $W$ and $G$ by
$$
 W(\delta,\gamma;\alpha,\beta)1_c=
 P_{\delta\gamma}^*(F^\vee\otimes1_a\otimes F)P_{\alpha\beta},\qquad
 G(\delta,\gamma;\alpha,\beta)=
 \left(\frac{d_a d_c}{d_b d_d}\right)^{1/4} W(\delta,\gamma;\alpha,\beta).
 \tag{3}
$$
Entries outside composable paths with the same outer heights are zero. This uses the fourth-root correction of J1 in the separate coexistence proposal, here on the two-sided paths. All identities needed are given below.

**Output AT2.** The operation $\natural$ is an antiunitary involution, $G\ge0$, and $S_V(G)=G$. On the ordinary space $V^{\otimes 2n}$ let $S_n$ be its inside-square-root sandwich. There is a unitary $U_n$ preserving the closed path subspace and acting by the same two-edge unitary on every inside pair such that, with $J_n$ from AT1,
$$
 S_n=(U_n J_n)\,\mathcal T_n\,(U_n J_n)^*
 \tag{4}
$$
and zero on the orthogonal complement of the closed paths. The isometries $U_nJ_n$ intertwine cell shifts. In particular
$$
 \|S_n\|=\lambda_n^2,\qquad \operatorname{Tr} S_n^t=\sum_p Z_p(n,t)^2\quad(t>0).
$$

**⟨1⟩1.** The involution and the path cup have the stated form. In particular
$$
 r_a=\sum_{b,\alpha:a\leadsto b}\sqrt{d_b/d_a}\,P_{\alpha\,\alpha^\natural}.
 \tag{5}
$$

**Proof.** Close the two outer $u$ strands in the equality for $(\alpha^\natural)^*\beta^\natural$. By A1 §1 (P), the trace on $a$ equals $(d_a/d_b)\operatorname{tr}(\alpha\beta^*)=d_a\langle\beta,\alpha\rangle$. Simplicity gives the reversed inner product. Applying $\natural$ twice cancels the factors and applies a zigzag on each of the two sides. In (5) the summands are $(1_u\otimes\alpha\alpha^*\otimes1_u)r_a$ and sum to $r_a$.

**⟨1⟩2.** $G$ is positive and self-turned.

> **⟨2⟩1.** On fixed outer endpoints the matrix $W$ is positive.
>
> **Proof.** Postcomposition by $F^\vee\otimes1_a\otimes F$ is positive, as $F^\vee=F$. Formula (3) multiplies the matrix on both sides by the positive diagonal with entry $(d_a d_c)^{1/8}d_b^{-1/4}$. This also proves positivity of $G$.
>
> **⟨2⟩2.** In the rightward reading with cup on the right and cap on the left,
> $$
> W(\gamma,\beta^\natural;\delta^\natural,\alpha)
>  =\sqrt{\frac{d_a d_c}{d_b d_d}} W(\delta,\gamma;\alpha,\beta).
> $$
>
> **Proof.** Follow the path from $d$ to $a$ to $b$. The right cup (5) appends $\beta,\beta^\natural$ through $c$ with coefficient $\sqrt{d_c/d_b}$. The middle coupon acts on the two middle edges and has matrix $W$ by path composition. The cap at $d$ selects $\delta^\natural,\delta$ with coefficient $\sqrt{d_a/d_d}$. In the original category this operation bends the two right $u$ legs with the cup at the right and the two left $u$ legs in the reverse order. Thus on $F$ it is the turn of PR155 §1 and on $F^\vee$ the opposite turn of A24 §1. Both fix the coupon since $F=F^\vee$ and $S(F)=F$. This calculation may be done in edge bases containing the selected vectors, then extended by multilinearity. The ordinary cup of $V$ has the same calculation with both coefficients one.
>
> **⟨2⟩3. QED.** The dimension ratio in (3) is inverted on rotation. Its new fourth root times the displayed square root is the original fourth root. The matching of heights rotates with the four corners, giving the zeros in both readings.

**⟨1⟩3.** The unweighted inside and outside layers $A',B'$ on paths intertwine by $J_n$ with the respective doubled original layers.

**Proof.** Away from the seam apply AT1 item 1 to $F^\vee\otimes1_a\otimes F$ and use $F=F^*$. For the wrapped pair use AT1 item 2 to shift by one edge, apply the same word and shift back. Thus $A'^{1/2}B'A'^{1/2}=J_n\mathcal T_n J_n^*$ on paths.

**⟨1⟩4.** On the paths with successive heights $a_0,\dots,a_{2n}=a_0$, let $D$ be the product of the inside two-edge diagonal factors from ⟨2⟩1 of ⟨1⟩2. The layers of $G$ there are $D A'D$ and $D^{-1}B'D^{-1}$.

**Proof.** Each even height occurs as an outer endpoint twice on the first matching and each odd height as the middle once. Thus $D=\prod_{j\ {\rm even}}d_{a_j}^{1/4}\prod_{j\ {\rm odd}}d_{a_j}^{-1/4}$, counting $0,\dots,2n-1$. The other matching gives its inverse. Any mismatch of adjacent heights is killed on the matching containing it and preserved by the other. The same holds for the square roots because these act blockwise, so $S_n$ is zero off the closed paths.

**⟨1⟩5. QED.** Let $C=(DA'D)^{1/2}D^{-1}$, so $C^* C=A'$. In each inside pair and each block of fixed outer heights, extend the polar partial isometry to a unitary. Take the product of these extensions to get $U_n$ with $C=U_n A'^{1/2}$ on paths. Each extension acts as identity on noncomposable pairs if extended to the full ordinary space. Since $S_n=C B'C^*$ on paths, (4) follows by ⟨1⟩3. The same factors act on every inside pair, giving cell covariance, and the trace and norm formulas follow using PR151 VR0(ii).

## 3. Local operations and the neutral expectation

**Inputs.** Keep AT1–2 and write $I_n=U_n J_n$. Fix a proper segment of $k$ whole cells and write $X=D=u^{2k}$ on this segment and $Y'=\bar D$ for its left word. The exterior consists of whole cells. With $X',D'$ there, the order in AT1 is $\bar D'\,\bar D\, a\, X X'$ in a chart starting on the segment. Write
$$
 \mathcal B=\bigoplus_a \operatorname{End}(Y' a X),\qquad
 \mathcal W=\operatorname{End}(Y')\otimes\operatorname{End}(X)
 \ \subset\ \mathcal B,\quad s\otimes t\longmapsto (s\otimes1_a\otimes t)_a .
$$
Let $\pi$ denote the action of $\mathcal B$ on $\mathcal L_n$ through $J_n$. An element $b$ acts by $1_{\bar D'}\otimes b_a\otimes1_{X'}$ at height $a$. It is a star representation, possibly with missing blocks. Put $P^0$ equal to the projection of $\mathcal L_n$ onto $K_{1,n}\otimes\overline{K_{1,n}}$.

**Output AT3.** Every ordinary operator $x$ on $2k$ consecutive $V$ letters starting at a cell can be compressed to a tuple $b\in\mathcal B$ such that $I_n^* x I_n=\pi(b)$, preserving the norm bound and positivity. This tuple does not depend on $n$. Conversely every tuple can be implemented with its own norm bound. There is a positive unital contraction $E:\mathcal B\to\mathcal W$, depending only on the segment, and a $c>0$ depending only on $\mathcal C$, such that
$$
 P^0\pi(b)P^0=P^0\pi(E b)P^0,\qquad
 E b\ge c b\quad(b\ge0).
 \tag{6}
$$
Under AT1, $\pi(E b)$ is a neutral word on the product of the original chain and its complex conjugate, restricted to the diagonal pair of punctures in $\mathcal L_n$. It acts on the same segment and its norm on the **full** product is at most $\|b\|$.

**⟨1⟩1.** The compression and implementation statements hold.

**Proof.** Undo the inside-pair unitaries $U_n$ only on this segment. Compress to composable paths, keeping fixed their two outer heights. If an exterior is present it fixes those two heights by the untouched edges, so exactly these matrix blocks occur between closed paths. The segment paths with input $a$ and endpoint $b'$ are the isometry basis of $\operatorname{Hom}(b',Y'a X)$. Their matrices give the tuple. Conversely extend the tuple by zero on noncomposable paths and conjugate by the segment unitaries. These operations preserve positivity and the norm bound. Here and below a segment is proper, with at least one exterior cell.

**⟨1⟩2.** Define $E$ by taking, at each $a$, the conditional expectation onto $\mathcal W$ preserving spherical trace divided by $d_a$ on the middle strand, then averaging with probabilities $d_a^2/\mathcal D$. It is positive, unital and contractive, with the following explicit formula.

> **⟨2⟩1.** Decompose $Y'=\bigoplus_y H_y\otimes y$ and $X=\bigoplus_x K_x\otimes x$ by isometries, with multiplicity spaces $H_y,K_x$. Then
> $$
> (E b)_{yx}
> =\sum_a\frac{d_a}{\mathcal D\,d_y d_x}
> (\operatorname{id}_{H_y\otimes K_x}\otimes\operatorname{tr}_{y a x})
>                (b_{a;yx,yx}).
> \tag{7}
> $$
>
> **Proof.** Keep only the diagonal $(y,x)$ blocks. On each take the normalised spherical trace over $y a x$ of dimension $d_y d_a d_x$, retaining the ordinary multiplicity matrix. Weight by $d_a^2/\mathcal D$. This gives (7).
>
> **⟨2⟩2. QED.** The formula is a convex combination of compressions followed by normalised partial traces on each matrix block. Hence it is completely positive, preserves the identity and is contractive.

**⟨1⟩3.** The first equality in (6) holds.

**Proof.** In (2) at $p=1$ the vector is $\sqrt{d_a/\mathcal D}$ times $l^\flat\otimes1_a\otimes k$, with $l^\flat:1\to\bar D'Y'$ and $k:1\to X X'$. Take the matrix element of the tuple between two such vectors. Closing the external $X',\bar D'$ gives by A1 §1 (P) and cyclicity
$$
 \sum_a \frac{d_a}{\mathcal D}\operatorname{tr}_{Y'a X}
                  \big(b_a(L\otimes1_a\otimes K)\big)
$$
where $L$ is the partial trace over $\bar D'$ of $l^\flat (l'^\flat)^*$ and $K$ the partial trace over $X'$ of $k k'^*$. Formula (7) preserves exactly these pairings. This proves the asserted compression.

**⟨1⟩4.** There is a common $c>0$ in (6).

> **⟨2⟩1.** Let $r_0=|\operatorname{Irr}\mathcal C|$, $d_*=\max_i d_i$ for ordinary simples and
> $$
> k_*=\max_{a,x,y,z\ {\rm simple}}\dim\operatorname{Hom}(z,y a x).
> $$
> Then one can take $c=(r_0^2 k_*\mathcal D d_*^2)^{-1}$.
>
> **Proof.** A positive block matrix on a direct sum of $k$ spaces is at most $k$ times its block diagonal by the squared-norm inequality for a sum of $k$ vectors applied to its positive square root. First pinch $b_a$ over the at most $r_0^2$ pairs $y,x$. Within each pair, resolve $y a x$ into simples $z$ with multiplicities $k_z\le k_*$. The matrix for each $z$ is at most $k_z$ times the tensor product of its partial ordinary trace over the $k_z$ index with that index's identity, by the same pinch followed by bounding each diagonal piece by their sum. The partial spherical trace dominates that ordinary trace since it also sums the other positive blocks and $d_z\ge1$. Finally (7) retains the $a$ summand with coefficient at least $1/(\mathcal D d_*^2)$. Combine the comparisons.
>
> **⟨2⟩2. QED.** The bound holds on every summand $a$ with the same $c$, independently of the two exterior words, segment width and multiplicities of $X,Y'$.

**⟨1⟩5. QED.** The map $s^\vee\mapsto\overline{s^*}$ on the left word is a complex linear star isomorphism to the conjugate matrix algebra, by unitarity of the dual functor and reversal of products. Use AT1 item 1 at the segment and its cell translates. This represents $\mathcal W$ by a neutral word on $\mathcal C\boxtimes\overline{\mathcal C}$ with site $u\boxtimes\bar u$ (the bar here means the conjugate category copy). The right factor of the height tuple acts on the original chain and the left on its conjugate. In this formula the permutation of the two ordinary matrix factors of $\mathcal W$ uses only the external tensor product. There is no swap of adjacent objects in $\mathcal C$. The representation preserves the bound of ⟨1⟩2 on the full product. This completes AT3.

## 4. A charged coupon becomes an ordinary local mark

**Inputs.** Keep AT3. Let $p$ be simple in the centre and $t:a_p X\to X$ be any coupon. Let $B_p(t):K_{1,n}\to K_{p,n}$ be the endpoint of A54.2, so in the chart beginning on this segment $B_p(t)k=(t\otimes1_{X'})(1_{a_p}\otimes k)$. Identify $D=X$ and $D'=X'$.

**Output AT4.** There is a local ordinary mark $x_t$ on the same segment, $\|x_t\|\le\sqrt{d_p}\,\|t\|^2$, such that for any $k,l\in K_{1,n}$,
$$
 x_t I_n(k\otimes\bar l)
 =d_p^{-1/2} I_n\big(B_p(t)k\otimes\overline{B_p(t)l}\big).
 \tag{8}
$$
There is no projection onto intermediate energies. In particular if $p\ne1$, the output is orthogonal to the input unit-pair summand.

**⟨1⟩1.** Take $s:Y'\to Y'a_p$ determined by
$$
 (s\otimes1_D)R_D=(1_{Y'}\otimes t^*)R_D .
$$
Then $\|s\|\le\sqrt{d_p}\,\|t\|$.

**Proof.** Since $t^*:D\to a_p D$, use $s=((t^*)^\vee\otimes1_{a_p})(1_{Y'}\otimes R_{a_p})$. By A1 §1 (T) with the nested cup this gives the equation. It is unique by a zigzag. Take norms using the unitary dual functor.

**⟨1⟩2.** Define the tuple
$$
 b_a=(1_{Y'a}\otimes t)(1_{Y'}\otimes e_{a,p}\otimes1_X)
                         (s\otimes1_{a X}).
$$
It implements (8) on paths.

**Proof.** On the unit pair (2) gives the input component $\sqrt{d_a/\mathcal D}\,l^\flat\otimes1_a\otimes k$. Acting by the inserted $s$ on the last $Y'$ of $\bar D'Y'$ changes $l^\flat$ into $(B_p(t)l)^\flat$. Indeed expand $R_{DD'}=(1_{\bar D'}\otimes R_D\otimes1_{D'})R_{D'}$ and use ⟨1⟩1. The next factor passes the resulting $a_p$ through height $a$, and the right coupon gives $B_p(t)k$. Comparison with (2) at $p$ leaves exactly $d_p^{-1/2}$.

**⟨1⟩3. QED.** Use the implementation by AT3 ⟨1⟩1, which preserves the space of composable paths and both endpoints, hence sends closed paths to closed paths. The norm is at most that of the tuple, which has the bound in the output by ⟨1⟩1 and the unitary crossing. Apply AT1 to shift the chart as needed.
