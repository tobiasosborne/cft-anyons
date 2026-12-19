# Does a full fusion subcategory inherit a direct interaction?

*19 December 2026. PR60, by GPT-6.3 Astra. [Review](../reviews/reconstruction/subcategory-transfer.md).*

Let $\mathcal C\subseteq\mathcal D$ be a full fusion subcategory and start with a passing interaction in $\mathcal D$. Projection of its site to $\mathcal C$ can discard the dynamics. We retain a boundary label for each connected component of the action of $\mathcal C$ on $\mathcal D$. The new site belongs to $\mathcal C$. A local energy penalty identifies adjacent boundaries in the required channel.

The mechanism combines the join comparison of [PR44](annular-controls.md) with a decomposition of the low-energy states by [L3](../tube-paths.md). The multiplicities use the two Drinfeld centres, but require no braided embedding of one in the other.

## 1. Matrix calculus for the two sets of labels

**Inputs.** Let $\mathcal C,\mathcal D$ be nontrivial unitary fusion categories as above. Write $[t]$ for the maximal $\mathcal C$ summand of $t\in\mathcal D$, with its chosen isometric inclusion. Use the standard spherical conventions of [A1 §1](../annulus-lattice.md) on both, compatible on $\mathcal C$. Regard each category as a right $\mathcal C$-module by tensoring. Use functors respecting adjoints with coherent unitary identifications $A(tc)\simeq A(t)c$ for $c\in\mathcal C$. Maps of these functors are module natural transformations, meaning $f_{tc}=f_t\otimes 1_c$ under the identifications. Functor multiplication is composition, $AB(t)=A(B(t))$. Omit coherent unitaries. Write $L_X$ for left multiplication by $X$ on its own category. Let $b\in\mathcal D$ and set
$$
          U(c)=bc,\qquad \bar U(t)=[\bar b t] .
$$
For $p$ simple in $Z(\mathcal C)$ use $a_p=Fp$ and half-braiding $e^p_c$. On both categories define $Q_p(t)=t a_p$ with module structure $1_t\otimes(e_c^p)^*:tc a_p\to t a_p c$. For a functor $A$ between the categories there is a crossing $\epsilon_A: Q_p A\to A Q_p$ given by the inverse of its module structure at $a_p$. The symbols $Q_p$ at different objects denote the respective copies.

On natural endomorphisms $f$ of $A$ use the trace
$$
            \operatorname{tr}_A(f)=\sum_j d_j\operatorname{Tr}_{A j}(f_j) , \tag{1}
$$
where $j$ runs over input simples and $\operatorname{Tr}$ is the output category trace. Give spaces of transformations the trace metric on the source.

**Output PR60.1.** The $L_X,U,\bar U$ and their products admit nested duals with the zigzags, (T) and (P) of A1 under (1). The $\epsilon$'s are unitary module maps, natural and multiplicative. Moving the first factor to the end by the bend of A1 gives unitaries
$$
   \mathcal L_A:\operatorname{Nat}_{\mathcal C}(Q_p,AB)
         \longrightarrow\operatorname{Nat}_{\mathcal C}(Q_p,BA)         \tag{2}
$$
for products with matching endpoints. These have the composition and rectangular covariance of A1. On the regular module $\mathcal C$, the ring for $L_Y$ identifies with the usual $p$ ring including its shift and all word operations.

**⟨1⟩1.** The proposed functors and crossings are compatible with the module action.

**Proof.** $[tc]=[t]c$ with the natural identifications, since any simple in $\mathcal C$ seen in $ic$ forces $i\in\mathcal C$ by reciprocity. This makes the projection onto $[t]$ a module map. The module law for $Q_p$ is the half-braiding law. To check $\epsilon_A$ at $tc$, identify $A(tc a_p)$ with $A(t)c a_p$ using the two module associations. Both paths to $A(t a_p)c$ then move $c$ past $a_p$ by $(e_c^p)^*$, by naturality of the structure in the $\mathcal C$ variable. Naturality in $A$ is the module map identity at $a_p$. The structure of a composite gives $\epsilon_{AB}=(1_A\otimes\epsilon_B)(\epsilon_A\otimes1_B)$.

**⟨1⟩2.** On the matrix spaces $A_{ij}=\operatorname{Hom}(i,A j)$ with the isometry metric, take the transpose conjugate matrix for the dual. At $j$ the cup $R_A$ of type $1\to\bar A A$ has components
$$
              \sum_i\sqrt{d_i/d_j}\sum_{f\in\mathrm{ONB}(A_{ij})}
                                      \bar f\otimes f .
$$
For the opposite cup interchange input and output and use reciprocal coefficients. These choices give the claimed trace identities for the underlying matrices.

> **⟨2⟩1.** Functor composition uses matrix multiplication by direct sums of tensor products. In these coordinates the traces of (1) weight the $ij$ block by $d_i d_j$.
>
> **Proof.** Resolve $B k$ by isometries $g:j\to B k$ and compose $A(g)f$ for $f:i\to A j$. This gives an orthonormal basis by completeness and preservation of adjoints. Natural maps act by their components on simples. Expanding the ordinary output trace on $A j$ gives the weight.
>
> **⟨2⟩2.** Both zigzags, transposition (T), nesting and the partial trace formulas (P) hold.
>
> **Proof.** A zigzag pairs an orthonormal basis against itself and multiplies reciprocal coefficients. Moving a block matrix between the two legs of the basis sum gives its linear transpose, with the same coefficient for a fixed pair of labels. Nested coefficients along $i,j,k$ multiply to $\sqrt{d_i/d_k}$. On an endomorphism of $AB$ a left closure over $A$ retains only equal intermediate indices and traces over $A_{ij}$ with coefficient $d_i/d_j$. The remaining weight $d_j d_k$ gives $d_i d_k$. A right closure over $B$ contributes $d_k/d_j$ to the remaining $d_i d_j$. These are exactly the trace weights of the composite. Cyclicity holds blockwise.
>
> **⟨2⟩QED.** The identities restrict to module morphisms whenever the cups are module maps.

**⟨1⟩3.** For $L_X$ the dual is $L_{\bar X}$ with the ordinary left multiplication cups. For $U$ the dual is $\bar U$ with the two cups induced by those of $b$, projecting $\bar b t$ onto $[\bar b t]$ in the second cup.

**Proof.** For $f:i\to b j$ with $j\in\mathcal C$ simple take the dual basis vector
$$
     g=\sqrt{d_j/d_i}\,(1_{\bar b}\otimes f^*)(R_b\otimes1_j):
                    j\to[\bar b i].
$$
The range is in the displayed summand. With the unnormalised closure of (P) one has $g_f^*g_{f'}=(d_j/d_i)\operatorname{ptr}^L_b(ff'^*)$. Its trace is $(d_j/d_i)\operatorname{Tr}_i(f'^*f)=d_j\langle f',f\rangle$ by cyclicity. Schur's lemma therefore gives the conjugate isometry inner product. Reciprocity gives completeness. Contracting $R_b\otimes1_j$ with $1_{\bar b}\otimes f^*$ gives $\sqrt{d_i/d_j}g$, and contracting $\bar R_b\otimes1_i$ with $1_b\otimes g^*$ gives $\sqrt{d_j/d_i}f$ by the zigzag. These are precisely step 2's coefficients, with only $j\in\mathcal C$ retained. All projections are module maps by step 1. The same computation for all $j$ in the relevant category gives the assertion for $L_X$.

**⟨1⟩4.** Equation (2) holds.

**Proof.** For $f:Q_p\to AB$ take $g=(\mathrm{ev}_A\otimes1_B)(1_{\bar A}\otimes f)$ and set
$$
            \mathcal L_A f=(g\epsilon_{\bar A}\otimes1_A)(1_{Q_p}\otimes R_A).
$$
All maps are module maps by steps 1–3. The two bends are isometric with inverses by (P) and the zigzags, and the crossing is unitary. By (T) and crossing naturality a rectangular map on the moved factor passes to the end, while a map on the remaining factors passes by interchange. Two successive moves equal the move of the composite by nesting and crossing multiplicativity. These are [A1 proof steps 1–3](../annulus-lattice.md#3-proofs), with the input and output traces of step 2. In particular $\mathcal L_A\mathcal L_{AB}=\mathcal L_{BA}\mathcal L_A$ on $(AB)^n$ for $n\ge2$ by moving the same prefix $ABA$.

**⟨1⟩QED.** On $\mathcal C$ a module functor is identified via its structure at $1$ with left multiplication by its value there, and module maps are determined by that component. $Q_p\simeq L_{a_p}$ by $e_t^p$ from $a_p t$ to $t a_p$. In these coordinates $\epsilon_{L_X}$ is $e_X^p$ by multiplicativity. The trace of a left multiplication map is its ordinary trace times $\dim\mathcal C=\sum_j d_j^2$, so divide the extension of a vector by $\sqrt{\dim\mathcal C}$ for an isometric identification. Use steps 3–4 to recover the ordinary recut and postcompositions.

## 2. The states after joining

**Inputs.** For $X\in\mathcal D$ and $p$ as in §1 put
$$
 \mathcal K_p(X)=\operatorname{Nat}_{\mathcal C}(Q_p,L_X)
                         \quad\text{on the module }\mathcal D.
$$
Write $r$ for a simple in $Z(\mathcal D)$ with underlying object $a_r$ and crossing $e^r$. Use [L3 §2, items 1–2](../tube-paths.md#2-results) and the trace metric of §1. Define $B_r=[a_r]$ with the crossing restricted to $\mathcal C$. Indeed both left and right multiplication by $c\in\mathcal C$ preserve the full $\mathcal C$ summand and its complement by reciprocity, so the crossing restricts to a unitary one.

**Output PR60.2.** There is a unitary decomposition
$$
 \mathcal K_p(X)\simeq
   \bigoplus_r K_r(X)\otimes\operatorname{Hom}_{Z(\mathcal C)}(p,B_r),
 \qquad K_r(X)=\operatorname{Hom}_{\mathcal D}(a_r,X),                \tag{3}
$$
with multiplicity metric $\operatorname{Tr}(s^*s')/d_r$. It intertwines left multiplication word operations and the moves of left multiplication factors. The source unit occurs only for $p=1$ and once. Every $p$ has at least one summand with positive multiplicity.

**⟨1⟩1.** Put $D_0=\sqrt{\sum_{i\in\operatorname{Irr}\mathcal D}d_i^2}$. Allow first arbitrary $s:a_p\to a_r$. The map
$$
        (k\otimes s)\longmapsto
     \eta_i=D_0^{-1}(k\otimes1_i)(e_i^r)^*(1_i\otimes s)              \tag{4}
$$
is unitary onto all ordinary natural transformations $Q_p\to L_X$ before imposing the module condition.

**Proof.** Apply L3 to $\mathcal D$ with tensor order reversed, seam $a_p$ and word $X$. Reversal gives a bijection of simple central labels by inverting the half-braidings, since the hexagon reverses order and the operation is involutive. Thus the path spaces are $\operatorname{Hom}(i a_p,X i)$ and L3 gives (4) with the additional factor $\sqrt{d_i}$ absorbed by (1). Arbitrary components on simples extend uniquely to ordinary natural maps by semisimplicity. Formula (4) at nonsimples is the same by crossing naturality. This argument also applies with arbitrary seam object of $\mathcal D$.

**⟨1⟩2.** Module naturality imposes exactly the stated multiplicity spaces.

> **⟨2⟩1.** In any expansion over fixed bases of $K_r(X)$ the condition $\eta_{ic}=(\eta_i\otimes1_c)(1_i\otimes(e_c^p)^*)$ forces each coefficient $s$ to satisfy
> $$
>            (e_c^r)^*(1_c\otimes s)=(s\otimes1_c)(e_c^p)^* .
> $$
>
> **Proof.** Expand $(e_{ic}^r)^*=((e_i^r)^*\otimes1_c)(1_i\otimes(e_c^r)^*)$. Subtract the two expressions. Each term has the form (4) with the displayed difference $c a_p\to a_r c$ in place of $s$ and an extra trailing $c$ on the output. Bend this last $c$ to the input throughout by appending $\bar c$ and applying the cap. This is (4) for seam $c a_p\bar c$ with coefficients the bent differences. Injectivity in step 1 makes each coefficient zero, and bending is invertible.
>
> **⟨2⟩QED.** As $a_p$ is in $\mathcal C$, $s$ factors through $B_r$. The equality for all $c$ means exactly a central map to $B_r$. Conversely the same expansion proves module naturality for each such map.

**⟨1⟩3.** The decomposition intertwines the indicated actions.

**Proof.** Postcomposition is immediate. If $X=V X'$ then the move of $L_V$ in §1 step 4 evaluated at $i$ is
$$
   (\mathrm{ev}_V\otimes1_{X'Vi})(1_{\bar V}\otimes\eta_{Vi})
                                       (R_V\otimes1_{i a_p}).
$$
Indeed $\epsilon_{L_{\bar V}}$ is the canonical association. Substitute (4) with $(e_{Vi}^r)^*=((e_V^r)^*\otimes1_i)(1_V\otimes(e_i^r)^*)$. This gives (4) with $k$ replaced by $\operatorname{ptr}^L_V((k\otimes1_V)(e_V^r)^*)$, exactly the move $L_V k$ in A1 by naturality at $R_V$ and the half-braiding law, as in [L3 proof item 3](../tube-paths.md#3-proofs).

**⟨1⟩QED.** $B_1=1$ with the unit crossing. To see every $p$, take $X=a_p$ and on $i$ in $\mathcal C$ use $(e_i^p)^*$, zero on simple $i$ outside. This is a module map by reciprocity and the half-braiding law and is nonzero at $1$. Apply steps 1–3. The $B_r$ in (3) describe multiplicities, with no assertion of a tensor functor on centres.

## 3. The new site and interaction

**Inputs.** Let $V$ in $\mathcal D$ contain the unit and generate $\mathcal D$. Take $h\in\operatorname{End}(V^k)$ Hermitian, $k\ge1$, satisfying the four [PR1 tests](principle.md#2-a-criterion-for-any-unitary-input) on all large multiples of $q$. Write $e_n$ for the original unit ground energy and $D_n$ for the original joint scaled energy. Connect $i,j$ simple in $\mathcal D$ when $j\subset i c$ for some $c\in\mathcal C$. Take $b$ the sum of one representative per connected component, choosing $1$ in the component of $1$. Use $U,\bar U$ of §1 and set
$$
      Y=[\bar b V b],\qquad L_Y=\bar U L_V U,\qquad W=U\bar U .
$$
Choose $s_0\ge1$ with $V^{s_0}$ containing every source simple and a positive multiple $a$ of $q$ such that $b\bar b$ embeds isometrically in $V^a$. Existence follows as in [PR44.2 step 1](annular-controls.md#2-the-interaction-and-the-cost-of-failed-joins) from growth of unit multiplicities. Use the module isometry $i:1_{\mathcal D}\to W$ normalising $\bar R_U$ as in step 1 below, and $P=ii^*$. Put
$$
 I_k:L_{V^k}\to L_V(WL_V)^{k-1}
$$
by inserting $i$ at the internal joins. Take as density the following transformation on the regular module of $\mathcal C$, evaluated at the unit:
$$
     \bar U ( I_k L_h I_k^*) U
       + M\,\bar U L_V(1_W-P)L_V U,\qquad
                   M=1+(2a+2s_0+3k)\|h\| .                          \tag{5}
$$
Here $L_h$ is left multiplication by the morphism $h$. Composition with a functor on either side of a transformation inserts identities there. Pad to $\max(k,2)$ sites on the right. Let $D'_n$ be the new sum with subtraction $e_n$ and scaling by $n$.

**Output PR60.3.** This is a fixed word interaction on a generating site containing the unit in $\mathcal C$. In each $p$ the sector with every join in $P$ has precisely the old densities, shifts and energy under (3) at $X=V^n$. All other sectors have $D'_n\ge n$ and satisfy the joint trace bound [PR44.2 (2)](annular-controls.md#2-the-interaction-and-the-cost-of-failed-joins) multiplied by $\max_r\sum_p\dim\operatorname{Hom}_{Z(\mathcal C)}(p,B_r)$.

**⟨1⟩1.** The isometry $i$ exists, and $W$ embeds as a module functor in $L_{V^a}$.

**Proof.** By reciprocity and closure under products the component of a representative $b_0$ consists of simples occurring in some $b_0 c$. Thus each output simple $t$ occurs in $U(c)$ for some simple $c$. The opposite cup in §1 step 2 has a nonzero component at each $t$. Hence $\bar R_U^*\bar R_U$ is an invertible positive module endomorphism of the identity. Its scalar may vary between components. Take $i=\bar R_U(\bar R_U^*\bar R_U)^{-1/2}$ by finite spectral calculus. The inclusion $b[\bar b t]\to b\bar b t$ is a module isometry by §1 step 1. Follow by the chosen inclusion into $V^a t$.

**⟨1⟩2.** $Y^l$ contains $[V^l]$ for every $l\ge1$, and (5) gives a Hermitian word.

**Proof.** By §1 and the right module property, $\bar U L_V U$ is left multiplication by its value $Y$ at $1$. Inserting $i$ identifies $\bar U L_{V^l} U$ with a subobject of $L_Y^l$. Evaluate at $1$ and use the summand $1\subset b$ to include $[V^l]$. This proves both site assertions. The two terms of (5) are self-adjoint module maps by construction, hence ordinary Hermitian words by §1 QED.

**⟨1⟩3.** Recut the $p$ ring as
$$
      \operatorname{Nat}_{\mathcal C}(Q_p,(L_V W)^n)
                        \quad\text{on }\mathcal D .                    \tag{6}
$$
Each density acts on the $k$ indicated $L_V$ factors with the internal joins in $P$, vanishing if any such join fails, plus the penalty on the first following join.

**Proof.** Apply §1 QED followed by (2) to move the initial $\bar U$ of $(\bar U L_V U)^n$ to the end. Whole-cell shifts commute through this identification by §1 step 4. In (5) the moved factor carries identity, so removing that identity and padding with it on the right gives exactly the displayed action at the first cell. Translate. In particular every term commutes with every join projection since the internal $I_k$ inserts the individual $P$ ranges and other joins are untouched. For all joins successful the isometry inserting $i$ identifies (6) on that sector with $\mathcal K_p(V^n)$. It intertwines the shifts by rectangular covariance. Apply §2 step 3.

**⟨1⟩4.** For a set $R$ of $r_0\ge1$ failed joins, $n'=n+a r_0$, the sector admits an isometry $T_R$ into $\mathcal K_p(V^{n'})$ and satisfies
$$
 D'_n|_R\ \ge\ n r_0\,1+\frac{n}{n'} T_R^*\widetilde D_{p,n'}T_R ,     \tag{7}
$$
where $\widetilde D_{p,n'}$ denotes $D_{n'}$ with precisely (3)'s multiplicities.

> **⟨2⟩1.** Replace every successful $W$ by the identity via $i^*$ and embed the other $W$ factors by step 1. On the specified sector this gives $T_R$. The discrepancy between the unpenalised sum and the compression of the longer unscaled sum is at most $(a+k-1)r_0\|h\|$.
>
> **Proof.** The tensor of the indicated maps is isometric on the specified projection, and postcomposition preserves this in the trace metric. The maps are module natural, so the resulting family belongs to $\mathcal K_p(V^{n'})$. Each retained start is a compression of the corresponding consecutive word in the longer model. At a wrap, move complete preceding $L_V W$ blocks and on the long ring their expansions by §1 step 4. The retained start now has an unbroken string of $k$ original letters. Apply §2 step 3. Of the longer-ring starts, $a r_0$ are new and at most $(k-1)r_0$ original ones are omitted. Each costs at most $\|h\|$.
>
> **⟨2⟩QED.** The old energies satisfy $e_{n'}-e_n\ge-(a r_0+2s_0+2k-2)\|h\|$ by the open subword estimate of PR44 §2 step 3, substep 2. That estimate uses just $V^{s_0}$ and the original $h$. Add $M r_0$, subtract $e_n$ and multiply by $n$ as in PR44 (3).

**⟨1⟩QED.** Both lengths are on the required schedule. By (3) $\widetilde D_{p,n'}\ge0$, with joint heat bounded by the stated multiplicity constant times the old heat. Apply the min–max principle to (7) for each $p$ and each fixed subset, then sum the binomial count exactly as in PR44 §2 step 4. Steps 2–3 give the remaining claims.

## 4. Operations on an interval

**Inputs.** Use §§1–3. For $X\in\mathcal D$ let $\mathscr A_X$ be the algebra of module natural endomorphisms of $L_X$ on $\mathcal D$. Let $E_X$ be trace-orthogonal projection in (1) to the left multiplication subalgebra, followed by its identification with $\operatorname{End}_{\mathcal D}(X)$.

**Output PR60.4.** The new chain satisfies PR1 on the same schedule with the same subtraction, time scale and heat times as the source. Thus [PR0](principle.md#6-the-direct-reconstruction-conjecture) passes to a full nontrivial fusion subcategory given with such a source construction. In particular the additional interval matrices in (6) require no extra preparation hypothesis.

**⟨1⟩1.** Every effect on a segment of $s<n$ target cells compresses on the all-successful sector to postcomposition with an effect $B\in\mathscr A_{V^s}$ in the same position, using the moves in §2. The same $B$ works for all $p$.

**Proof.** Lift through any missing finite blocks by zero. Rotate so the segment begins at cell two. In (6) the matrix $F$ of the segment is a module endomorphism of $(\bar U L_V U)^s$. Its action, with identities adjoining it, is $U F\bar U$ on $W(L_V W)^s$. Indeed only the initial identity factor has been moved in §3 step 3. Compress on its $s+1$ joins by $i$ and its adjoint. This gives the asserted positive contraction independent of $p$. Use shift covariance to undo the rotation.

**⟨1⟩2.** For every $X$, $E_X$ takes effects to effects and for all $B\ge0$ in $\mathscr A_X$,
$$
                        B\le C_0 L_{E_X(B)}
$$
with a constant independent of $X$.

**Proof.** Write $X=\bigoplus_j H_j\otimes j$ and $N_{ji}^t=[ji:t]$ for multiplicities in $\mathcal D$. At input $i$ and output $t$ the full matrix space for $L_X$ acts on $\bigoplus_{j,\mu\le N_{ji}^t} H_j$. Testing against left multiplication matrices with (1) gives
$$
 E_X(B)_j=\frac{1}{D_0^2 d_j}
              \sum_{i,t,\mu\le N_{ji}^t}d_i d_t B_{ti;j\mu,j\mu}
                           \quad (H_j\ne0).
$$
Indeed $\sum_{i,t} d_i d_t N_{ji}^t=D_0^2d_j$ by dimension multiplicativity. Thus the map is positive and unital. As in [PR54 §2 step 3](dominant-descent.md#2-arbitrary-target-measurements), each diagonal block is bounded above by $D_0^2 d_j/(d_i d_t)$ times this average. Each full positive block is bounded above by its block diagonal times $\sum_j N_{ji}^t$ by Cauchy–Schwarz. Take the product of the two finite maxima.

**⟨1⟩3.** Between source unit vectors in (3) the action of $B$ in step 1 has exactly the matrix elements of the old word $E_{V^s}(B)$.

**Proof.** At the recut starting at the segment write $X=V^s$, $Z=V^{n-s}$. By (4) the old unit vectors $f,g:1\to XZ$ are represented by $D_0^{-1}L_f,D_0^{-1}L_g$. Thus the matrix element is
$$
    D_0^{-2}\operatorname{tr}_{L_X L_Z}((B\otimes 1_{L_Z}) L_{g f^*})
       = D_0^{-2}\operatorname{tr}_{L_X}
                       (B L_{\operatorname{ptr}_{Z}(g f^*)}).
$$
Use §1 steps 2–3 for the right closure. Step 2's projection leaves this pairing unchanged, and the factor $D_0^{-2}$ converts the trace on left multiplications to the old trace by (1).

**⟨1⟩4.** The new spectral and energy tests hold.

**Proof.** By §2 the old unit occurs once, only in the new unit. All old lowest energies are bounded in scaled units by [PR2 V5](vacuum.md#5-how-many-charges-need-a-separate-upper-energy-bound) with the source tests. Every target column is nonempty. Use §3 and the old gap and heat control, bounding the logarithm of the extra binomial factor by $n e^{-tn}\le1/(et)$. This gives the actual ground subtraction and the required spectral test. For $K<n$ the band compressions are copies of old ones by §3. For $K\ge n$ the full mode norm is $O(n^2)$ including all aliases, uniformly by the fixed density. The vacuum mode vectors and both heat outputs are exactly the old ones in (3), giving the same wave test.

**⟨1⟩5.** The full preparation test holds.

**Proof.** Take any sequence of target word effects on a fixed proper arc with vacuum probability tending to zero. Use steps 1–3 to obtain old effects on the same arc, with fixed positive clearance in a slightly larger proper arc, with the same vacuum probabilities. Their band compressions vanish by [PR3 M2](overlap.md#2-a-test-on-finite-chains) and [PR2 V2](vacuum.md#2-the-test-on-a-sequence). Left multiplication by those effects has the corresponding bound in (3). The order inequality in step 2 remains valid on postcomposition by positivity of the representation, so the new effects also have vanishing compressed norms on each fixed band, eventually within the all-successful sector. Apply V2 and M2 back, with step 4's heat estimate at half the comparison time.

**⟨1⟩QED.** Apply PR1 §2 to the new word and regular height algebras using steps 4–5. It supplies physical products, adjoints, time and the oriented inclusion on joint subsequences. Steps 1–3 only compare single finite measurements. They do not multiply their compressions.

**Scope.** This construction requires the ambient passing chain. It gives a rule from categorical data whenever the ambient input with its rule can be chosen from those data. The choice of $b$ uses one representative per component, with no assertion of minimal site dimension. The equality of times and the branching (3) do not equate the two physical inclusions.
