# A Haar transform for anyons

*Study, 14 December 2026. **W1** and **W2** passed independent review. The referee verdicts and the repairs made are in [reviews/wavelets.md](reviews/wavelets.md).*

**Question.** Is there a wavelet transform for anyons on a subdivided interval that is unitary, local and exact, and which subdivision trees give the same transform?

**Answer in brief.** On a fixed nested dyadic hierarchy of cells every unitary braided fusion category has an exact many-body Haar transform with Parseval, an exact local low-pass projection and local refinement of observables (W1). Suppose the refinement of the coarse vacuum projection must not depend on how three equal cells are merged. Then within occupancy-preserving natural gates only $\mathrm{sVec}$ survives, and there the transform is the free-fermion Haar transform (W2). The only other category with no obstruction is $\mathrm{Vec}$, where there are no anyons to test.

## Setting

Let $\mathcal C$ be a unitary braided fusion category with unitary braiding $c_{x,y}\colon x\otimes y\to y\otimes x$, simple classes $\mathrm{Irr}$ and vacuum $1$. The reverse braiding gives the mirror transform throughout. Associators and unitors are suppressed by coherence ([EGNO, Thm 2.9.2](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=57), [kinematics.md](kinematics.md)), except in the last step of W2 where the associator is written. Put
$$X=1\oplus H,\qquad H=\textstyle\bigoplus_{a\in\mathrm{Irr}\setminus\{1\}}a,$$
with isometric inclusions $i_0\colon1\to X$ and $\iota_a\colon a\to X$. Write $p_0=i_0i_0^*$ for "empty" and $n=1_X-p_0$ for "occupied". A cell holds at most one anyon.

Take nested partitions $P_0,\dots,P_J$ of an interval, where $P_j$ has $2^j$ cells and each cell of $P_{j-1}$ is the union of two consecutive cells of $P_j$. Every cell has a length $\ell>0$. No padding is used, because the finest partition has exactly $2^J$ cells. On $P_j$ and for a total charge $z\in\mathrm{Irr}$ put
$$\mathcal H_{j,z}=\mathrm{Hom}_{\mathcal C}(z,X^{\otimes 2^j}),\qquad \langle f,g\rangle\,1_z=f^*g .$$

**Occupation basis.** For labels $x_1,\dots,x_N\in\mathrm{Irr}$, with $0$ standing for the vacuum $1$, and $\mu\in\mathrm{Hom}(z,x_1\otimes\dots\otimes x_N)$ write $[\![x_1\cdots x_N]\!]\mu=(\iota_{x_1}\otimes\dots\otimes\iota_{x_N})\mu$ with $\iota_0=i_0$. Distinct label strings give orthogonal subspaces and each map $\mu\mapsto[\![x]\!]\mu$ is isometric.

## The gate

For a parent cell of length $\ell=\ell'+\ell''$ with children $\ell'$ (left) and $\ell''$ (right) put $c=\sqrt{\ell'/\ell}$ and $s=\sqrt{\ell''/\ell}$, so $c,s\in(0,1)$. Let $e^{(1)}_a=\iota_a\otimes i_0$ and $e^{(2)}_a=i_0\otimes\iota_a$, both isometries $a\to X\otimes X$. The **analysis gate** is
$$G=p_0\otimes p_0+n\otimes n+\sum_{a\ne1}\Big[(c\,e^{(1)}_a-s\,e^{(2)}_a)e^{(1)*}_a+(s\,e^{(1)}_a+c\,e^{(2)}_a)e^{(2)*}_a\Big]\in\mathrm{End}_{\mathcal C}(X\otimes X).$$
It fixes the empty pair and $H\otimes H$ and rotates a lone anyon between the two cells. The output legs are read as **active** (left) and **detail** (right). It is natural and unitary, and needs no braiding. The **synthesis** isometry is
$$v=G^*(1_X\otimes i_0)\colon X\to X\otimes X,\qquad v\,i_0=i_0\otimes i_0,\qquad v\,\iota_a=c\,e^{(1)}_a+s\,e^{(2)}_a .$$
So $v$ spreads one anyon over the two children with the $L^2$-normalised Haar scaling weights and creates nothing.

## One scale

Let $m=2^{j-1}$. Applying $G$ to each sibling pair of $P_j$ gives legs $A_1D_1A_2D_2\cdots A_mD_m$. Let $\beta_m\in\mathrm{End}_{\mathcal C}(X^{\otimes2m})$ be the positive lift of the shuffle to $A_1\cdots A_m\,D_1\cdots D_m$, in which each $D_i$ crosses the $A_k$ with $k>i$ by $c_{X,X}$ and no other crossing occurs. Any reduced word gives the same morphism because positive lifts satisfy the braid relations. With
$$\Phi\colon\bigoplus_{y,w}\ \underbrace{\mathcal H_{j-1,y}}_{\text{coarse}}\otimes\underbrace{\mathcal H_{j-1,w}}_{\text{detail}}\otimes\underbrace{\mathrm{Hom}(z,y\otimes w)}_{\text{channel}}\longrightarrow\mathcal H_{j,z},\qquad f\otimes g\otimes h\mapsto(f\otimes g)\,h,$$
define the one-scale transform $U_j=\Phi^{-1}\circ(\beta_mG^{\otimes m})\circ(\,\cdot\,)$. Let $\Omega_m=i_0^{\otimes m}\in\mathcal H_{j-1,1}$ be the **empty detail**. It is one vector. The trivial-charge detail sector $\mathcal H_{j-1,1}$ is larger, since for $m\ge2$ it contains pairs $a\otimes\bar a$ fused to $1$.

**Theorem W1.** For every unitary braided fusion category and every nested dyadic hierarchy the following hold.

1. **Unitarity.** $U_j$ is unitary.
2. **Synthesis.** $V_jf:=U_j^*(f\otimes\Omega_m\otimes\rho_z)$, with $\rho_z\colon z\to z\otimes1$, equals $v^{\otimes m}\circ f$. It is an isometry $\mathcal H_{j-1,z}\to\mathcal H_{j,z}$.
3. **Low-pass identity.** $V_jV_j^*=U_j^*\big(1\otimes|\Omega_m\rangle\langle\Omega_m|\otimes1\big)U_j$ is postcomposition with $(vv^*)^{\otimes m}=\bigotimes_{\text{pairs}}G^*(1\otimes p_0)G$, a product of commuting two-cell projections.
4. **Multiresolution.** Put $L_j=V_J\cdots V_{j+1}\mathcal H_{j,z}$ and $W_j=L_{j+1}\ominus L_j$. Then $L_0\subset L_1\subset\dots\subset L_J=\mathcal H_{J,z}$ and
$$\mathcal H_{J,z}=L_0\oplus W_0\oplus\dots\oplus W_{J-1}.$$
Iterating $U$ on the coarse factor gives a unitary
$$\mathcal U\colon\mathcal H_{J,z}\to\bigoplus\ \mathrm{Hom}(y_0,X)\otimes\bigotimes_{k=0}^{J-1}\mathcal H_{k,w_k}\otimes\bigotimes_{k=0}^{J-1}\mathrm{Hom}(y_{k+1},y_k\otimes w_k),$$
summed over $y_0,\dots,y_{J-1},w_0,\dots,w_{J-1}$ with $y_J=z$. The channel factor is a left comb. Parseval $\|f\|^2=\sum\|(\mathcal Uf)_\bullet\|^2$ holds and $\mathcal U^{-1}=\mathcal U^*$ is synthesis. Under $\mathcal U$ the space $W_j$ consists of the vectors whose details at levels $j+1,\dots,J-1$ equal $\Omega$ and whose level-$j$ detail is orthogonal to $\Omega$. The projection onto $L_j$ is postcomposition with $\bigotimes_{B\in P_j}v_Bv_B^*$, where $B$ runs over the cells of $P_j$ and $|B|$ is the number of finest cells in $B$. Here $v_B\colon X\to X^{\otimes|B|}$ has $v_B\,i_0=i_0^{\otimes|B|}$ and $v_B\,\iota_a=\sum_{i\in B}\sqrt{\ell_i/\ell_B}\;i_0^{\otimes(i-1)}\otimes\iota_a\otimes i_0^{\otimes(|B|-i)}$ with $i$ running over the finest cells of $B$. The range of $v_Bv_B^*$ is "block $B$ is empty, or holds one anyon in its Haar scaling state".
5. **Local refinement.** $\alpha_j(T)=U_j^*(T\otimes1\otimes1)U_j$ is a unital $*$-homomorphism $\mathrm{End}(X^{\otimes m})\to\mathrm{End}(X^{\otimes2m})$ with $\alpha_j(T)\,v^{\otimes m}=v^{\otimes m}T$. If $T$ acts on coarse cells $k,\dots,l$ then $\alpha_j(T)$ acts on their children $2k-1,\dots,2l$ only, as $(G^{\otimes})^*\beta_W^*(T\otimes1)\beta_W\,G^{\otimes}$ on that window, with $\beta_W$ the window's own shuffle. The same holds for observables on detail legs. A one-cell observable $t$ refines to $G^*(t\otimes1)G$ with no braid.

*Proof.* (1) For $f,f'\in\mathcal H_{j-1,y}$, $g,g'\in\mathcal H_{j-1,w}$ and channels $h,h'$ one has $\big((f\otimes g)h\big)^*(f'\otimes g')h'=h^*(f^*f'\otimes g^*g')h'$. By Schur this vanishes unless $y=y'$ and $w=w'$, and otherwise equals $\langle f,f'\rangle\langle g,g'\rangle\,h^*h'$. So $\Phi$ is isometric, and it is onto because $X^{\otimes m}\otimes X^{\otimes m}$ is semisimple. Postcomposition with the unitary $\beta_mG^{\otimes m}$ is unitary.

(2) $\beta_m^*(1\otimes i_0^{\otimes m})$ moves vacuum strands only. By naturality of the braiding in the vacuum leg and $c_{1,X}=1$ it equals $(1\otimes i_0)^{\otimes m}$ in interleaved order. Hence $V_jf=(G^*(1\otimes i_0))^{\otimes m}f=v^{\otimes m}f$, and $v^*v=1$.

(3) Under $\Phi$ the projection onto $\mathcal H_{j-1,y}\otimes\mathbb C\Omega_m\otimes\mathrm{Hom}(z,y\otimes1)$ is postcomposition with $1\otimes p_0^{\otimes m}$. Naturality of the braiding in each leg gives $\beta_m^*(1\otimes p_0^{\otimes m})\beta_m=(1\otimes p_0)^{\otimes m}$ interleaved. Conjugating by $G^{\otimes m}$ gives the claim, since $vv^*=G^*(1\otimes p_0)G$.

(4) Nesting holds because $V_{j+1}\mathcal H_j\subset\mathcal H_{j+1}$. The decomposition and Parseval follow from (1) and (3) by induction on $J-j$. The composite $V_J\cdots V_{j+1}$ is postcomposition with $\bigotimes_{B\in P_j}v_B$, obtained by composing the $v$'s down the tree. Weights multiply as $\sqrt{\ell'/\ell}\sqrt{\ell_i/\ell'}=\sqrt{\ell_i/\ell}$ and telescope.

(5) Write $W_A$ and $W_D$ for the $A$-legs and $D$-legs of the window. The permutation of $\beta_m$ factorises into the window's own shuffle $\beta_W$ followed by crossings of $W_A$ and $W_D$ with outside strands and of outside strands with each other. Inversions are counted pair by pair, so the lengths add and the factorisation is reduced. After $\beta_W$ the blocks $W_A$ and $W_D$ are adjacent strands in the same order at both ends. An outside strand ends on one side of both strands of $W_A$ or both of $W_D$, because they are adjacent there, so it crosses a block entirely or not at all. Hence $\beta_m=C\beta_W$ with $C$ a product of cable crossings. Naturality of $c$ in cabled arguments slides $T\otimes1$ through $C$, and the gates and shuffles outside the window cancel in the conjugation. $\square$

**Circuit picture.** $G^{\otimes m}$ is one layer of disjoint two-cell gates. $\beta_m$ has $m(m-1)/2$ crossings and depth $m-1$ as a nearest-neighbour circuit, so the Hilbert-space unitary $U_j$ is not a bounded-depth local circuit. It is bookkeeping of tensor order. Observables still refine exactly locally by (5), and the low-pass projection never sees the braid by (3). The braid is visible only on observables spanning several cells.

## A two-anyon example

Take $J=2$ with pairs $(1,2)$ and $(3,4)$ and gate parameters $(c_1,s_1)$ and $(c_2,s_2)$. Put $a$ in cell $2$ and $b$ in cell $3$ with channel $\mu\in\mathrm{Hom}(z,a\otimes b)$. Then
$$U_2\,[\![0ab0]\!]\mu=s_1c_2\,[\![ab]\!]\mu\otimes[\![00]\!]\otimes\rho_z-s_1s_2\,[\![a0]\!]\otimes[\![0b]\!]\otimes\mu+c_1c_2\,[\![0b]\!]\otimes[\![a0]\!]\otimes c_{a,b}\,\mu-c_1s_2\,[\![00]\!]\otimes[\![ab]\!]\mu\otimes\lambda_z,$$
in the order coarse $\otimes$ detail $\otimes$ channel, with $\lambda_z\colon z\to1\otimes z$. The coefficients square-sum to $1$. Only the third term braids, because there the detail anyon $a$ of pair $1$ passes the active anyon $b$ of pair $2$. Its channel is $c_{a,b}\mu\in\mathrm{Hom}(z,b\otimes a)$. For $a=b$ this is the $R$-matrix acting on the multiplicity space $\mathrm{Hom}(z,a\otimes a)$, a phase when $N^z_{aa}=1$ and a unitary matrix otherwise. For Fibonacci it depends on whether $\tau\tau$ fuse to $1$ or $\tau$.

**Why this is many-body.** On the one-anyon sector $U$ is the ordinary Haar transform of $\ell^2(\text{cells})$. Beyond it two things differ from applying Haar to each amplitude. A sibling pair holding two anyons goes to an active–detail pair with amplitude $1$, the exterior rule, and not to the products $c^2,cs,\dots$ of a tensor-product transform. Reordering details past actives multiplies fusion channels by $R$-matrices that depend on the total charge. Neither is visible from any single amplitude.

**The half-$E_8$ test.** On a two-cell detail string for the minimal site of the even category, $\dim\mathrm{Hom}(1,X^2)=4$. One vector is empty. The other three are pairs $a,\bar a$ fusing to $1$, one for each nontrivial simple. Keeping every detail of trivial *charge* would retain three unwanted states even on this tiny example. The count uses only fusion. For a full braiding we can apply W1 in the quantum double with its own set of simple labels. The weaker half-braiding construction on the original site is treated in [the Fock study](fock.md).

## W2. Changing the tree

Merge three equal cells into one in two ways, with legs written left to right.

- The **left tree** applies $G_{1:1}$ to cells $(1,2)$, giving legs $(A,D_1,3)$. It then braids $D_1$ over cell $3$ by $c_{X,X}$, giving $(A,3,D_1)$, and applies $G_{2:1}$ to $(A,3)$.
- The **right tree** applies $G_{1:1}$ to cells $(2,3)$, giving $(1,A,D_1)$, and then $G_{1:2}$ to $(1,A)$. No braid occurs.

Both end with legs $(A',D_2,D_1)$. Here $r=\ell':\ell''$ labels the ratio of the left and right child, and the gate $G_r$ is used wherever that ratio occurs. Write $\mathcal A_L,\mathcal A_R\in\mathrm{End}_{\mathcal C}(X^{\otimes3})$ for the two analysis maps and $\alpha_\bullet(p_0)=\mathcal A_\bullet^*(p_0\otimes1\otimes1)\mathcal A_\bullet$ for the refinement of "the coarse cell is empty".

**Hypotheses.** Each $G_r\in\mathrm{End}_{\mathcal C}(X\otimes X)$ is unitary, satisfies $G_rv_r=1\otimes i_0$ with $v_r$ the standard synthesis of ratio $r$, and commutes with the occupancy $n\otimes1+1\otimes n$. The standard gate of the previous section is one such choice.

**Theorem W2.** Assume the hypotheses and $\alpha_L(p_0)=\alpha_R(p_0)$ in $\mathrm{End}_{\mathcal C}(X^{\otimes3})$.

1. If $H=0$ then $X=1$, $\mathcal C\simeq\mathrm{Vec}$ and there is nothing to test.
2. If $H\ne0$ then $\mathcal C$ is braided equivalent to $\mathrm{sVec}$, $H=s$ is its odd line, and $G_{1:1}=(1\otimes K)G$ with $G$ the standard gate and $K$ a unitary of $X$ with $Ki_0=i_0$.

Conversely in $\mathrm{sVec}$ with the standard gates $\alpha_L(T)=\alpha_R(T)$ for every $T\in\mathrm{End}(X)$.

*Proof.* **Normal form.** Occupancy splits $X\otimes X$ into $1\otimes1$, the one-anyon part $\bigoplus_a(e^{(1)}_a,e^{(2)}_a)$ and $H\otimes H$. The condition $G_rv_r=1\otimes i_0$ fixes the vacuum and sends $c\,e^{(1)}_a+s\,e^{(2)}_a$ to $e^{(1)}_a$. Unitarity then sends $-s\,e^{(1)}_a+c\,e^{(2)}_a$ to $j_ae^{(2)}_a$ with $|j_a|=1$. On $H\otimes H$ the gate acts by some unitary $U_r\in\mathrm{End}_{\mathcal C}(H\otimes H)$.

**Gauge.** The detail leg of each gate is never acted on again except by braids, and naturality of $c$ slides a unitary on it through those. So replacing $G_r$ by $(1\otimes K)G_r$ changes $\mathcal A_\bullet$ to $(1\otimes K_2\otimes K_1)\mathcal A_\bullet$ with unitaries $K_1,K_2$ on the legs $D_1,D_2$. This leaves $\alpha_\bullet(p_0)$ unchanged, because $p_0\otimes1\otimes1$ commutes with a unitary on the last two legs. Choosing $K=p_0+\sum_a\bar j_a\,\iota_a\iota_a^*$ sets every $j_a=1$ and keeps $U_r$ an arbitrary unitary. From now on every $j_a=1$. Write $U=U_{1:1}$.

**Sectors.** Gates and braids preserve occupancy, so $\alpha_\bullet(p_0)$ is block diagonal in the number of anyons. With $\varphi=(1,1,1)/\sqrt3$ the active row of both analysis maps on one anyon is $\varphi$, as $c'(1,1,0)/\sqrt2+s'(0,0,1)=\varphi$ for the left tree and $c''(1,0,0)+s''(0,1,1)/\sqrt2=\varphi$ for the right tree, with $c'=\sqrt{2/3}$, $s'=\sqrt{1/3}$, $c''=\sqrt{1/3}$, $s''=\sqrt{2/3}$. The map from cells to $(A',D_2,D_1)$ is unitary on the one-anyon sector and no braid occurs there, so both trees give $\alpha(p_0)=(1-|\varphi\rangle\langle\varphi|)\otimes1$. On no anyon both give $1$, and on three anyons both give $0$ since the active leg cannot be empty. Only the two-anyon sector can distinguish the trees.

**Rows.** On the two-anyon sector "final active empty" means both spectators occupied. Label the input summands $A=[\![0HH]\!]$, $B=[\![H0H]\!]$, $C=[\![HH0]\!]$, each identified with $H\otimes H$ in left-to-right order, and take the target $[\![0HH]\!]$ in the order $(A',D_2,D_1)$. With $c=c_{H,H}$ the tracking is as follows.

| input | left tree, last step onto $[\![0HH]\!]$ | factor | right tree, last step onto $[\![0HH]\!]$ | factor |
|---|---|---|---|---|
| $A$ | $D_1$ takes the anyon, passes cell 3, then $(0,b)\mapsto c'(0,b)$ | $\tfrac1{\sqrt2}\sqrt{\tfrac23}\,c$ | $U$ on $(2,3)$, then $(0,a')\mapsto c''(0,a')$ | $\sqrt{\tfrac13}\,U$ |
| $B$ | $(a,0)\mapsto-\tfrac1{\sqrt2}(0,a)$, passes cell 3, then $c'$ | $-\tfrac1{\sqrt2}\sqrt{\tfrac23}\,c$ | $(0,b)\mapsto\tfrac1{\sqrt2}(0,b)$, then $(a,0)\mapsto-s''(0,a)$ | $-\tfrac1{\sqrt2}\sqrt{\tfrac23}$ |
| $C$ | $U$ on $(1,2)$, then $(a',0)\mapsto-s'(0,a')$ | $-\sqrt{\tfrac13}\,U$ | $(b,0)\mapsto-\tfrac1{\sqrt2}(0,b)$, then $(a,0)\mapsto-s''(0,a)$ | $+\tfrac1{\sqrt2}\sqrt{\tfrac23}$ |

The other branches of each row reach $[\![HH0]\!]$ or $[\![H0H]\!]$ because they leave $A'$ occupied or $D_1$ empty. In particular the blocks $U_{2:1}$ and $U_{1:2}$ never reach the target. Every weight is $1/\sqrt3$, so with the three summands read as $H\otimes H$ the rows are
$$L=\tfrac1{\sqrt3}(c,\,-c,\,-U),\qquad R=\tfrac1{\sqrt3}(U,\,-1,\,+1),$$
and on the two-anyon sector $\alpha_L(p_0)=L^*L$ and $\alpha_R(p_0)=R^*R$ as $3\times3$ block matrices. The test compares these operators and not the amplitudes $L$ and $R$.

**Gram identity.** The braiding is unitary, so $c^*c=1$. The $(A,B)$ entries give $-c^*c=-U^*$, so $U=1$. The $(B,C)$ entries give $c^*U=-1$, so $c_{H,H}=-1_{H\otimes H}$. The $(A,C)$ entries and the diagonal then agree. Replacing $c$ by $c^{-1}$ gives the same conclusion.

**Lemma.** If $Y\ne0$ and $c_{Y,Y}=\pm1_{Y\otimes Y}$ then $Y$ is simple. For an idempotent $p\in\mathrm{End}(Y)$ naturality of $c$ in the first argument gives $c_{Y,Y}(p\otimes1)=(1\otimes p)c_{Y,Y}$, hence $p\otimes1=1\otimes p$. Multiplying by $1\otimes(1-p)$ gives $p\otimes(1-p)=0$. If $p\ne0,1$ this is the idempotent onto $pY\otimes(1-p)Y$, which is nonzero because for nonzero $Z,Z'$ one has $Z\subset Z\otimes Z'\otimes Z'^*$, as $1$ is a summand of $Z'\otimes Z'^*$. So $p\in\{0,1\}$ and $Y$ is simple.

**One simple label.** Let $H\ne0$. By the Lemma $H=s$ is simple, so $\mathrm{Irr}=\{1,s\}$. The dual $\bar s$ is simple and not $1$, so $\bar s\cong s$.

**Squares.** Hexagon (8.2) of [EGNO, Def. 8.1.1](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=212) with $X=Y=Z=s$ reads $a^{-1}_{s,s,s}\,c_{s\otimes s,s}=(c_{s,s}\otimes1)\,a^{-1}_{s,s,s}\,(1\otimes c_{s,s})\,a_{s,s,s}$. With $c_{s,s}=-1$ the right side is $1$, so
$$c_{s\otimes s,s}=a_{s,s,s}.$$
Hexagon (8.1) with $X=s\otimes s$ and $Y=Z=s$ then expresses $c_{s\otimes s,s\otimes s}$ through $c_{s\otimes s,s}$ and associators only. So it is a canonical isomorphism built from associators, and by coherence it is the identity. The Lemma applied to $Y=s\otimes s$ shows that $s\otimes s$ is simple. Since $\bar s\cong s$ it contains $1$, so $s\otimes s\cong1$.

**Identification with $\mathrm{sVec}$.** Choose an isomorphism $v\colon1\to s\otimes s$. Naturality of $c$ in the first argument for $v$, with $c_{1,s}=1$ ([EGNO, Ex. 8.1.6](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=213)), gives $c_{s\otimes s,s}(v\otimes1_s)=1_s\otimes v$. With $c_{s\otimes s,s}=a_{s,s,s}$ this is
$$a_{s,s,s}\,(v\otimes1_s)=1_s\otimes v.\tag{\star}$$
Let $\mathrm{sVec}$ have simple objects $1=\mathbb C^{1|0}$ and $s=\mathbb C^{0|1}$ with trivial associator and $c_{s,s}=-1$. Define $F\colon\mathrm{sVec}\to\mathcal C$ by $F(1)=1$, $F(s)=s$ and the tensor structure $J_{s,s}=v^{-1}\colon s\otimes s\to1$, with the other components the unit constraints. The coherence condition of a monoidal functor is trivial for every triple containing $1$. For $(s,s,s)$ it reads $J_{s,s}\otimes1_s=(1_s\otimes J_{s,s})\,a_{s,s,s}$, which is $(\star)$. The braided condition of [EGNO, Def. 8.1.7](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=213) is trivial except for $(s,s)$, where both sides equal $-v^{-1}$. The functor is fully faithful because $\mathrm{End}(s)=\mathbb C$ and $\mathrm{Hom}(1,s)=0$, and it is essentially surjective. So $\mathcal C\simeq\mathrm{sVec}$ as braided categories. Finally $U=1$ undoes the gauge as $G_{1:1}=(1\otimes K)G$.

**Converse.** In $\mathrm{sVec}$, $X=\mathbb C^{1|1}$ and $X^{\otimes N}$ is the fermionic Fock space $\Lambda(\mathbb C^N)$, with $\mathrm{End}_{\mathcal C}(X^{\otimes N})$ its even part. The standard gate is $\Lambda(R)$ for the rotation $R$ with rows $(c,s)$ and $(-s,c)$, because the two-anyon block is $\det R=1$, so $U=1$. The braiding is $\Lambda$ of a transposition, which is $-1$ on two occupied cells, so $c_{H,H}=-1$. Hence every analysis map is $\Lambda(O)$ for an orthogonal $O$. The first row of $O$ is the active leg, with positive entries and the Haar weights of W1(4). For three equal cells it is $\varphi$ in both trees. Since $\Lambda(O)^*a_1^*a_1\Lambda(O)=a^*(\varphi)a(\varphi)$ we get $\alpha_L(n)=\alpha_R(n)$ as operators on the whole Fock space, and $\mathrm{End}(X)=\mathrm{span}\{1,p_0\}$. $\square$

**Equal projections, not equal amplitudes.** With $c=-1$ and $U=1$ one finds $L=-R$ on the two-anyon sector. The amplitudes differ by a sign and the projections $L^*L=R^*R$ agree. A test of equal amplitudes would reject $\mathrm{sVec}$.

**Difference on details.** In $\mathrm{sVec}$ the trees agree on the coarse leg and not on the detail legs. For three equal cells the left tree has wavelets $(-1,1,0)/\sqrt2$ and $(-1,-1,2)/\sqrt6$, the right tree $(0,-1,1)/\sqrt2$ and $(-2,1,1)/\sqrt6$. In the order $(D_2,D_1)$ they are related by the reflection with rows $(\tfrac12,\tfrac{\sqrt3}2)$ and $(\tfrac{\sqrt3}2,-\tfrac12)$, of determinant $-1$. Second quantised this is the sign $-1$ on two occupied details.

## Scope

- W1 is for one fixed dyadic hierarchy with positive cell lengths. It holds for every unitary braided fusion category with one copy of each charge per cell, and needs no padding. A scaling limit along a fixed hierarchy needs only W1.
- W2 compares the two merges of three equal cells. It tests only the vacuum projection of the coarse cell and only the gates listed in the hypotheses. For $\mathrm{Vec}$ the site object is $X=1$ and the test is empty. So W2 says nothing about ordinary $\mathrm{Vec}$ beyond the absence of anyons.
- Not covered are gates that change the occupancy, for instance fusion-type gates, different gates at the same ratio, several labels per site, unequal three-cell splits, trees on more than three cells and every statement about dynamics or a scaling limit.

## References

- Hexagon axioms, braided functors and $c_{1,X}=1$. [EGNO, Def. 8.1.1, Ex. 8.1.6, Def. 8.1.7](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=212), pdf pages 212–213, checked.
- Coherence for monoidal categories. [EGNO, Thm 2.9.2](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=57), pdf page 57. Its use together with the braiding is by the same principle (Joyal–Street) and is not pinned here.
- Wavelet renormalisation for free fermions. [OS, Def. 3.2](https://arxiv.org/pdf/2107.13834v3), summarised in [oar.md](oar.md).

## Open

- Whether fusion-type gates, which leave the occupancy-preserving class, give a tree-independent transform for non-abelian categories, with a pentagon-like compatibility in place of the Gram identity.
- Whether the many-body Haar transform of W1, along a fixed hierarchy, controls the Koo–Saleur approximants as the free-fermion wavelet RG does in OS.

## Diagnostics

- By hand the Gram identity excludes $\mathrm{Rep}(\mathbb Z_2)$ with $c=+1$, Fibonacci ($c_{\tau,\tau}$ has eigenvalues $e^{-4\pi i/5}$ and $e^{3\pi i/5}$), the semion ($c=\pm i$) and every category with two non-vacuum labels.
- No numerics were run.
