# Which Haagerup exchanges allow a moving line?

*19 December 2026. PR76, by GPT-6.3 Astra. Proposed.*

The exact crossing condition of [PR73](noninvertible-twist.md) is too strong for the [PR61 interaction](interaction-seed.md) on $\alpha+\rho$ and for the [PR72 variant](channel-transport.md) without the scalar exchange. A trivalent transfer between two different pairs of labels forces all four $\rho^2$ projections to pass the line.

The new trial uses equal coefficients for all four pair transfers on the **same site**. The path problem then reduces exactly to the two unitarities of PR73 on $\alpha\oplus\rho$, with an independent mate on the other orientation. The simpler replacement $D_1\mapsto1_{V^2}$ gives unequal coefficients and would require these unitarities on $\rho$ alone. No path existence is claimed. Both trials have positive local cup coefficients and a size-uniform kinetic contribution per strand from each kind of exchange. Removing the second exchange altogether would introduce a static sign on every strand and a degenerate unit ground.

## 1. What one trivalent entry forces

**Inputs.** In $\mathcal H_3$ take [PR61 §§1, 5](interaction-seed.md#5-choosing-labels-and-testing-haagerup), $V_0=\alpha$, $V_1=\rho$, $u=V\oplus\bar V$, $Y=u^2$. The four strand labels are denoted by $\alpha_+,\rho_+,\bar\alpha_-,\rho_-$, where the subscript marks the orientation. Identify the two copies of $\rho$ using the real standard duality of [A94.1](../trivalent-faces.md#1-four-diagrams). Use $d=d_\rho=(3+\sqrt{13})/2$, $d_0=1$, $d_1=d$. In this note $\rho_\pm$ denote copies of the simple, not density matrices.

Let $X\ne0$ be any object. For an admissible crossing $R:X u\to u X$ of [PR73.1 (1)](noninvertible-twist.md#1-transport-and-the-norm-of-the-selected-component), write $R^{[m]}$ for its successive crossing on $m$ strands. Say a word $H\in\operatorname{End}(u^m)$ passes $R$ if
$$
                 (H\otimes1_X)R^{[m]}=R^{[m]}(1_X\otimes H).          \tag{1}
$$
Consider a continuous path of admissible $R$ starting and ending at central crossings of $x,y$ with underlying object $X$. On $u^2$ let $E$ be the sum of the two equal-orientation projections and $P$ the projection onto the **whole unit isotypic subspace of the mixed orientations**. It consists of the four cup lines on two matched types in the two orders.

**Output PR76.1.** Suppose $E,P$ pass throughout the path. Suppose also that one fixed passing two-site word has a nonzero matrix block between one of the $\rho_+\rho_-,\rho_-\rho_+$ pairs and a mixed-orientation pair consisting of one invertible and one $\rho$. Then $x\simeq y$. No assumptions on low energies are needed.

**⟨1⟩1.** The passing condition is closed under the right partial trace of the last site and under products and adjoints on a fixed word.

> **⟨2⟩1.** For any strand $a$ and crossing $C:X a\to a X$ set
> $$
>  B(C)=(R_a^*\otimes1_{X\bar a})(1_{\bar a}\otimes C\otimes1_{\bar a})
>                                     (1_{\bar a X}\otimes\bar R_a).
> $$
> This is a unitary $\bar a X\to X\bar a$ when $C$ is admissible.
>
> **Proof.** $B(C)$ is the transpose of $C^\natural$ of PR73 (1). Transposing that expression reverses the order of its three factors and exchanges the two bends on $X$ for the two bends on $a$, by the zigzags in [A1 (T)](../annulus-lattice.md#1-setting). Equivalently, insert $C^\natural$ in the transpose formula there. The cap paired with $R_X$ and the cup paired with $\bar R_X^*$ each cancel, leaving the displayed formula. Transpose preserves unitarity.
>
> **⟨2⟩2.** The right partial trace of a passing two-site word passes the one-site crossing.
>
> **Proof.** Conjugate $H\otimes1_X$ by $R^{[2]}$ as in (1). Take the right trace over the last $u$ on both sides. For the second crossing use
> $$
>       (R\otimes1_{\bar u})(1_X\otimes\bar R_u)
>                =(1_u\otimes B(R))(\bar R_u\otimes1_X),
> $$
> by the zigzag. The two $B(R)$ factors on the right of $H$ cancel by ⟨2⟩1, giving $R^*(\operatorname{ptr}^R_u H\otimes1_X)R=1_X\otimes\operatorname{ptr}^R_u H$. The same calculation with more spectator legs works at greater length.
>
> **⟨2⟩QED.** Products and adjoints use unitarity in (1).

**⟨1⟩2.** Each crossing preserves all four marked strand labels.

> **⟨2⟩1.** The crossing preserves orientation.
>
> **Proof.** Write $R_{ab}$ for its block from orientation $b$ to $a$ with the $X$ leg understood. Initially $R_{bb}$ is invertible by central naturality. Wherever both diagonal blocks are invertible, preservation of $E$ implies
> $$
>           (1\otimes R_{-b,b})(R_{bb}\otimes1)=0
> $$
> on input with two signs $b$. Thus the other blocks vanish by faithful tensoring. The set where orientation is preserved is closed, and open by this invertibility argument and unitarity. Use connectedness.
>
> **⟨2⟩2.** The right partial trace of $P$ is the operator $1/d_i$ on either strand of type $i$.
>
> **Proof.** Each cup projection is a cup times cap divided by $d_i$ on that pair and gives $1/d_i$ by the partial trace zigzag. Exactly one such pair starts with each strand.
>
> **⟨2⟩QED.** Steps 1 and ⟨2⟩2 separate the types. Use ⟨2⟩1 for the signs.

**⟨1⟩3.** In the two orders of the alternating $\rho$ copies the unit projection passes the corresponding pair crossing. In at least one of the two orders a projection onto $r_i=\alpha^i\rho$ also passes, for some $i$.

**Proof.** Compress $P$ using step 2. On each matched $\rho$ pair this gives the unit projection. The additional nonzero block in the input has an irreducible end at the invertible-times-$\rho$ pair, of type $r_i$. Its product with its adjoint on the $\rho^2$ end is a positive multiple of the corresponding projection since $\rho^2$ is multiplicity-free. Both restrictions and the product pass by steps 1–2.

**⟨1⟩4.** A passing projection onto $r_i$ in one order forces all four projections in both orders.

> **⟨2⟩1.** Choose the opposite order as the first pair and write $C$ for its crossing $X\rho^2\to\rho^2 X$ with the signs suppressed. The repeat $C_2$ across two such pairs passes the operator taking $j_L$ to $j_R$, namely $j_R j_L^*$, where $j_L=e\otimes1_{\rho^2},j_R=1_{\rho^2}\otimes e$ for $e=R_\rho/\sqrt d$.
>
> **Proof.** On four alternating strands all three adjacent unit projections $p_{12},p_{23},p_{34}$ pass by step 3 and interchange. Their product $p_{34}p_{23}p_{12}$ equals $d^{-2}j_R j_L^*$ since $j_R^* p_{23} j_L=d^{-2}1_{\rho^2}$ by the two zigzags.
>
> **⟨2⟩2.** The quarter turn $S_\rho(H)$ of any passing middle pair operator $H$ passes $C$.
>
> **Proof.** Since the unit projection passes $C$, the restriction is $C(1_X\otimes e)=e\otimes A$ with $A$ unitary on $X$. The equality for $j_R j_L^*$ gives $C(A\otimes1)=(1\otimes A)C$ by the two-inclusion computation of [PR73.4 step 2](noninvertible-twist.md#4-a-rigidity-obstruction-and-the-haagerup-test). Normalise $C'=(1\otimes A^*)C$. Its repeat differs from $C_2$ by just the factor $A^{*2}$ on the outgoing $X$, so still passes the middle operator. Now $C'$ passes the cup exactly and intertwines the insertions $j_L,j_R$ with its repeat. Sandwich the middle operator between $j_R^*$ and $j_L$ to obtain $S_\rho(H)/d$ by [A24 §1](../turned-strip.md#1-the-cut). Passing $C'$ is equivalent to passing $C$.
>
> **⟨2⟩QED.** Use the projection of step 3 as $H$. Its turn has four distinct eigenvalues $1,x_0,y_0,z_0$ by A94.1 (1), with $x_0,y_0,z_0$ the three nonunit entries there. Thus all spectral projections pass. Repeat in the other order.

**⟨1⟩QED.** On the alternating copies all internal projection bonds now pass at every length. By PR73.4 steps 4–5 these generate $\operatorname{End}(\rho^6)$. Apply PR73.4 steps 1–3 to the pair crossing $C$ on $Y'=\rho^2$, which contains the unit and has full support in its square. Its endpoints are the central crossings on $\rho^2$ by naturality on the selected summands. Hence $x\simeq y$.

## 2. Two interactions that obstruct the exact path

**Inputs.** Keep §1. Take the heat bond $T$ of [PR61 §5](interaction-seed.md#5-choosing-labels-and-testing-haagerup) with the normalised basis sums, or $T^\circ$ of [PR72.4 (9)](channel-transport.md#4-haagerup-with-and-without-the-scalar-exchange). For the puncture application take $x=b$, $y=1+d_j$ of [L26 §3](../central-blocks.md#3-haagerup).

**Output PR76.2.** Neither bond admits the exact path of PR73.2 between inequivalent lifts. The conclusion also holds for a path satisfying the necessary density condition PR73 (9) if some limiting density $\rho_*$ has $E,P$ in its unital star algebra and has the nonzero block specified in §1. This last assertion is conditional on that density test.

**⟨1⟩1.** The two equal orientations have eigenvalue $-1/4$. On the mixed space the operator $J_0$ of PR61 vanishes off $P$, and on $P$ its eigenvalues are $\pm(1+d)/(2\sqrt d)$.

**Proof.** The equal orientations have no exchange. On the mixed orientations $J_0$ takes a cup of type $i$ to a cup of the other type. Indeed the inverse turn of $P_i\otimes P_j$ on $V^2$ is the unnormalised cup on $V_j\bar V_j$ times the cap on $\bar V_i V_i$ by the defining turn. In orthonormal cup coordinates its amplitude for different types is $(1+d)\sqrt d/(2d)$ by PR61 (1). The opposite exchanges are adjoints.

**⟨1⟩2.** $E,P$ are spectral projections of each full bond.

**Proof.** On the mixed orientations the diagonal term equals $1/4$. The added exchange has norm $1/4$ and preserves the mixed unit isotypic subspace by categorical block structure. Thus on the complement of $P$ in the mixed space the spectrum is in $[0,1/2]$. On $P$ it lies within $1/4$ of $1/4\pm(1+d)/(2\sqrt d)$. Since $(1+d)/(2\sqrt d)>1$, these intervals avoid both $-1/4$ and $[0,1/2]$. Use step 1.

**⟨1⟩3.** Each bond has a nonzero block of the required form.

**Proof.** In $V^2$ the $r_1$ basis sum uses $\alpha\rho$ and $\rho^2$. The off-diagonal entry between them in the projection is $1/2$, unchanged by removing the unit projection in PR72.4. The inverse-turn rule of PR61.1 step 2 gives the block from $\bar\alpha\rho$ to $\rho\bar\rho$ or its mate, with the corresponding mixed signs. The turn is invertible on these blocks. The other terms have no such entries by step 1.

**⟨1⟩QED.** Passing the bond forces passage of both spectral projections by step 2. Use step 3 and §1. For the density version apply §1 to the density as passing word, without assuming it is a function of $T$. For $b$ and $1+d_j$, the underlying objects agree but the central lifts are inequivalent by L26. The conclusion concerns the particular crossing method. It neither rules out a low-energy state in $b$ nor establishes the extra density test.

## 3. Equal weights and the path on the whole orientation

**Inputs.** Keep §1. Write $c_{+,i}:1\to V_i\bar V_i$ and $c_{-,i}:1\to\bar V_i V_i$ for the standard unnormalised cups included in $u^2$. Define
$$
 \begin{split}
   H_{\ne}&=\sum_{i\ne j} c_{+,j}c_{-,i}^*+\text{adjoint},\\
   H_{=}&=\sum_i c_{+,i}c_{-,i}^*+\text{adjoint},\\
   J(a,b)&=a H_{\ne}+b H_{=},\qquad
   T(a,b)=J(a,b)-q\otimes q,\qquad a\ge1/\sqrt d,\quad b>0 .
 \end{split}                                                         \tag{2}
$$
In (2) $a$ always weights **different** types, $b$ weights the **same** type. The labels of the two central lifts in §1 are arbitrary. A plain path on an object $W$ means a continuous path $C:XW\to W X$ with both unitarities of PR73 (1) and the two prescribed central crossings as endpoints. It need not preserve any bond. If using the energy estimate of PR73.2 require Lipschitz paths throughout.

**Output PR76.3.** For $a=b$ an exact path for the bond $T(a,b)$ exists if and only if a plain path exists on $V=\alpha\oplus\rho$. For $a\ne b$ an exact path exists if and only if a plain path exists on $\rho$. The same equivalences hold for Lipschitz paths. The original replacement $D_1\mapsto1_{V^2}$ in PR61 (1) has
$$
               b=\frac1{4(1+d)},\qquad a=b+\frac{1+d}{2d},           \tag{3}
$$
so it is in the second case. The new trial is **$a=b=1$**. Its two unit multiplicities on each mixed orientation enter the exchange only through their total cup. No path existence for either condition is assumed here.

**⟨1⟩1.** On $P$, in the orthonormal cup bases, the exchange from $-+$ to $+-$ is
$$
          C=\begin{pmatrix}b&a\sqrt d\\a\sqrt d&bd\end{pmatrix}.
$$
The exchange vanishes off $P$.

**Proof.** Each unnormalised cup has norm $\sqrt{d_i}$. Use (2). The inverse turn from the identity on the positive pair is the matrix with $a=b=1$ by §2 step 1. Its norm is $1+d$. Adding the first exchange of PR61 gives (3).

**⟨1⟩2.** At unequal weights $a\ne b$, a path passing the bond preserves the two types separately and also the two orientations.

> **⟨2⟩1.** If $(p_0,p_1)$ is the unit positive Perron vector of $C$, the right partial trace of the top spectral projection of $T(a,b)$ acts on the two orientations of type $i$ by $p_i^2/(2d_i)$.
>
> **Proof.** $C$ is strictly positive in entries and symmetric. Its top strictly dominates the absolute value of the other eigenvalue and is at least $a\sqrt d\ge1$. The top of $T(a,b)$ is that value plus $1/4$. Its line has vector $\sum_{i,\sigma}p_i c_{\sigma,i}/\sqrt{2d_i}$. The other subspaces have energies $-1/4$ on equal orientations and $1/4$ off the cups in the mixed ones. In the partial trace all cross terms vanish by the orthogonality of the marked second legs. Use the zigzag.
>
> **⟨2⟩2.** The two coefficients coincide exactly at $a=b$.
>
> **Proof.** Equality requires the eigenvector ratio $p_1/p_0=\sqrt d$. The vector $(1,\sqrt d)$ is an eigenvector precisely when $b+ad=a+bd$, giving the equivalence since $d>1$.
>
> **⟨2⟩QED.** The spectral projection passes by functional calculus in (1). By §1 step 1 and ⟨2⟩1–2 its partial trace separates the types. On any ordered word of two different types the exchange vanishes. The two signs of the diagonal energy there distinguish equal orientations from opposite orientations. The continuity argument of §1 step 2 / ⟨2⟩1 applies on these different-type pairs, choosing the first type distinct from any specified second type. Thus the orientations are separately preserved.

**⟨1⟩3.** The balanced bond forces preservation of orientation. In both cases the necessary plain paths exist on the indicated objects if the exact path exists.

**Proof.** At $a=b$ the only nonzero singular value of $C$ is $b(1+d)>1$, so $E$ is the $-1/4$ spectral projection. Use §1 step 2 / ⟨2⟩1. Restrict to the positive orientation in the balanced case or its $\rho$ summand in step 2. Both unitarities restrict since the crossing and its $X$-bend are direct sums on preserved strand labels. Centrality gives the prescribed endpoints.

**⟨1⟩4.** For any plain crossing $C:XW\to W X$, the crossing $C_-=B(C)^*$ on $\bar W$ is admissible and together they pass both oriented cups with trivial action on the auxiliary object.

> **⟨2⟩1.** $C_-$ is unitary and $B(C_-)=C^*$.
>
> **Proof.** Use §1 step 1 / ⟨2⟩1 and the inverse bend. Explicitly insert $B(C)^*$ into $B$ with interchanged dual cups for $\bar W$. The two surrounding cup-cap pairs each reduce by a zigzag, leaving $C^*$. Hence $(C_-)^\natural$ is unitary by the same transpose formula.
>
> **⟨2⟩2.** The successive crossing on $W\bar W$ sends $1_X\otimes\bar R_W$ to $\bar R_W\otimes1_X$, and the reversed order has the other cup identity.
>
> **Proof.** Apply the identity in §1 step 1 / ⟨2⟩2 with $R=C$, then $1_W\otimes C_-$, which cancels $B(C)$. Interchange the orientations using ⟨2⟩1.
>
> **⟨2⟩QED.** For a central endpoint, its crossing on the dual object is exactly $C_-$ by naturality at the cup and uniqueness of the bend. All these operations preserve Lipschitz continuity in the fixed finite spaces.

**⟨1⟩QED.** At $a=b$ use step 4 with $W=V$. The exchange is the sum of the map between the **total** unnormalised cups and its adjoint times $b$, and this passes by the two cup identities. For unequal coefficients apply step 4 separately to $\rho$ and $\alpha$. On $\alpha$ join the given endpoints by a unitary path using a self-adjoint logarithm of the relative unitary. Its bend is automatically unitary since $\alpha$ is invertible and both cups in $B(C)$ are unitary. Now every individual term of (2) passes. The diagonal sign term passes in either case. Use steps 1–3 for the reverse implications.

## 4. Both exchanges remain active

**Inputs.** Take the fixed positive coefficients in (2), and also consider its two axes by setting one coefficient to zero. Use the same signed site $u$, the $M=2N$ rings and the joint heat conventions of PR61. Write $L(a,b)$ for the sum and $\Lambda(a,b)$ for its maximum. Write $X_{\ne},X_{=}$ for the respective sums of $H_{\ne},H_{=}$. The symbol $b$ in this section denotes a real coefficient only.

**Output PR76.4.** For any fixed $a\ge1/\sqrt d$, $b>0$, there is $c(a,b)>0$ such that at every large even $N$,
$$
  \Lambda(a,b)-\max\{\Lambda(a,0),\Lambda(0,b)\}\ \ge\ M c(a,b).       \tag{4}
$$
In particular on all bounded scaled bands both the different-type and the same-type exchanges have strictly positive mean densities, uniformly in size. No nonscalar one-strand observable commutes with the full sum. At $b=0$ there is an exactly conserved local sign and the unit ground is degenerate.

At $a,b$ as in (2), the finite turn, Gaussian bound, winding and spectral estimates of PR61.1, PR61.3–4 apply with $J=J(a,b)$, including the coefficient $3/8$ in PR61 (9). Thus PR62.1–2 apply under their respective hypotheses. These claims do not require a crossing path.

**⟨1⟩1.** For all nonnegative $a,b$ the cut turn has (R), and
$$
  \frac{\Lambda(a,b)}M\ge
             \frac18+\tfrac12\max\{a\sqrt d,bd\}.                     \tag{5}
$$

**Proof.** By §2 step 1, the turned exchanges give the positive diagonal weights $a,b$ on the two equal-orientation blocks according to different or equal types. The remaining turned term is $vv^*$ of PR61 (2), so the entire turn kills the cup. Apply PR10 T-A for the common top. For (5) use products of identical normalised pair vectors in the unit puncture. Take either the equal positive superposition of the type-zero $-+$ and type-one $+-$ cups or that of the two type-one cups, in each case normalising the cup lines first. Their internal exchanges have expectations $a\sqrt d$ and $bd$ respectively. In either state the internal diagonal value is $1/4$, both one-strand signs have zero mean, and a cross-dimer hop leaves the dimer sign subspace. This gives (5) including the recut.

**⟨1⟩2.** The estimates of PR61 and PR62 indicated in the output hold.

**Proof.** The turn from step 1 gives PR10 T-B, including the compressed energy bound, and the hypotheses of PR61.3. Both exchanges have only the two transfer patterns of PR61.1 step 2. On any one-strand shift eigenvector at the unit ground the mean of $J(a,b)$ is at least $1/8+a\sqrt d/2-1/4\ge3/8$ by (5). These are the only bond-specific inputs in PR61.4 and PR62.1–2.

**⟨1⟩3.** At $b=0$ let $s_i$ be the product of the orientation sign $2q_i$ and the type sign, $+1$ on type zero and $-1$ on type one. Each $s_i$ commutes with the sum, and the unit ground is degenerate.

> **⟨2⟩1.** Every nonzero exchange reverses both signs at each involved strand, and the diagonal term preserves them. Thus each $s_i$ is conserved. Simplicity would force a common sign independent of position by one-strand translation invariance.
>
> **Proof.** Apply (2) and the unit shift of A1. In a one-dimensional ground space the commuting self-adjoint unitaries act by signs related by translation.
>
> **⟨2⟩QED.** In the unit puncture the map $f\mapsto(f^*)^\vee$ with the order of the strands reversed by the nested duality is antiunitary by A1 (S), (P). It preserves the sum since $T=T^\vee=T^*$ and reverses the order of links, including the wrap by the recut identity of A1. In detail the one-strand bend becomes the opposite bend by transposing its cup and cap, so the set of translates is preserved. The type sign is fixed and $q^\vee=-q$. This maps any common constant sign to its negative, contradicting simplicity.

**⟨1⟩4.** There is no nonconstant one-strand conserved matrix for $a,b>0$.

**Proof.** Work in the three-strand word algebra around that site. It acts faithfully at large sizes since the complementary word contains all simples, by the rigidity argument of [PR20.2 step 1](cut-bonds.md#2-a-lower-bound-against-all-bounded-range-cup-hamiltonians). Compress the commutator to both neighbour signs positive on input and output. All hopping terms involving the tested site then vanish, leaving commutation with $q$ from the two diagonal terms. Inside each orientation the two simples are inequivalent, hence the matrix is now diagonal on the four labels. A change flipping the neighbour on just one side comes only from the link on that side. The two positive coefficients connect each sign and type to both types of the opposite sign on the tested site. Vanishing commutator forces all four diagonal entries equal.

**⟨1⟩5.** The following comparison applies on either axis when its ground expectation of the active exchange per strand is positive uniformly in size. Turning on the omitted exchange at any fixed positive coefficient gives a strictly positive gain per strand.

> **⟨2⟩1.** Let $L_0$ be the axis sum. Choose a unit ground $\Omega$ diagonalising all $s_i$ on the different-type axis, or all type signs on the same-type axis. For $X=\sum_i X_i$ the omitted exchanges on the links, the vectors $X_i\Omega$ are mutually orthogonal and orthogonal to $\Omega$.
>
> **Proof.** Step 3 covers the first axis. On the second axis only sign changes without any type change occur. In both cases the omitted exchange reverses precisely the two marks of its adjacent sites. These pairs of sites are distinct at the lengths under consideration.
>
> **⟨2⟩2.** $\|X\Omega\|^2\ge c_1 M$ for some $c_1>0$.
>
> **Proof.** Both local exchanges vanish off $P$ and are invertible on $P$ by the matrix of §3 step 1 applied separately to each. In particular $H_{=}^2\ge P$ and $H_{\ne}^2=dP$. The positive lower bound on the mean of the active exchange implies a positive lower bound on the mean of its support projections by the norm bound on that exchange. Use ⟨2⟩1 and sum the omitted squares.
>
> **⟨2⟩3.** Let $P_i'$ denote the projection at site $i$ onto its chosen mark, and set $K=\sum_i[X_i,P_i']$. For $0\le t\le t_*$ with $t_*>0$ fixed, put $F_t(v)=\langle e^{vK}\Omega,(L_0+tX)e^{vK}\Omega\rangle$. Then
> $$
>        F_t(0)=\max\operatorname{spec}L_0,\qquad
>        F_t'(0)\ge 2tc_1 M,\qquad |F_t''(v)|\le C M .
> $$
>
> **Proof.** The maximum occurs in the unit by step 1. By ⟨2⟩1 the skew-adjoint $K$ satisfies $K\Omega=X\Omega$. The first two bounds follow from stationarity of the initial eigenvector and ⟨2⟩2. For the second derivative bound the double commutator as in [PR27.2 step 2](channel-response.md#2-a-local-variation-of-the-ground-vector). Only overlapping links and then links meeting their union contribute, including across the recut. There are boundedly many triples per strand with bounded norms depending on the fixed coefficients and $t_*$.
>
> **⟨2⟩QED.** Taylor's inequality at $v=2tc_1/C$ gives gain at least $2c_1^2 t^2 M/C$ at the desired $t=t_*$. The constants may depend on the initial axis and $t_*$.

**⟨1⟩6.** Both gains in (4) are uniform at fixed positive coefficients in the stated range.

**Proof.** At $(a,0)$ step 1 bounds the active contribution per strand below by $a\sqrt d/2-1/8>0$. Use step 5 for turning on $b$. At $(0,b)$ if $bd>1/4$ the same argument gives the positive bound $bd/2-1/8$ and step 5 allows turning on $a$. If $bd\le1/4$, the norm estimate $\Lambda(0,b)/M\le1/4+bd\le1/2$ and step 1 give gain at least $1/8$.

**⟨1⟩QED.** Apply step 6 and take the smaller gain. At mean deficit $w$ the expectation of the different-type term $a X_{\ne}$ is at least $\Lambda(a,b)-\Lambda(0,b)-w$ by the variational bound. The same holds for $b X_{=}$ using the other axis. Divide by $M$ and take $w=O(1/N)$. Use steps 2–4 for the other claims.

## 5. What the local cup expansion retains

**Inputs.** Keep §3 with $a=b=\gamma\ge1/\sqrt d$, and put $J_i=J(\gamma,\gamma)_{i,i+1}$. These subscripts indicate positions.

**Output PR76.5.** The exchange maps satisfy $J_i J_{i+1}J_i=0$, with $J_i\ne0$. At equal weights a contractible loop with the orientation pattern fixed can be summed over its two types for a factor $1+d$. This does not identify the exchange operators with ordinary Temperley–Lieb generators.

**⟨1⟩1.** A nonzero exchange reverses two opposite signs. After nonzero successive exchanges at $i$ and $i+1$ the signs at $i,i+1$ are equal.

**Proof.** The input signs must be $(\sigma,-\sigma,-\sigma)$ for the first two changes, in that order. The resulting signs are $(-\sigma,-\sigma,\sigma)$. Use (2) to get the triple-product identity. The pair matrix of §3 step 1 is nonzero.

**⟨1⟩2.** A word of exchanges and diagonal sign gates decomposes into oriented cup-cap diagrams with local nonnegative weights. A contractible closed component in a disk contributes the claimed type sum.

**Proof.** Expand the matrix (2) as individual cup-cap terms, taking diagonal factors $e^{-t q_i q_{i+1}}$ at $t\ge0$. At each exchange choose one of the opposite incoming sign pairs and use its reverse on output. All cup-cap coefficients are $\gamma$, independent of the two type choices. Along a connected component the type must agree by orthogonality of the summands. A disk loop of fixed type evaluates to $d_i$ by standard spherical duality, removing inner loops first. The signs in the expansion are fixed, so the two contributions add to $1+d$.

**⟨1⟩QED.** Step 1 contradicts the nonzero right side of the ordinary cup relation $U_i U_{i+1}U_i=U_i$ of [G5 §2](../alternating.md#2-results), even after nonzero rescaling. Step 2 explains the surviving loop factor. Neither assertion concerns positivity after arbitrary torus closures.

**Next test.** At $a=b=1$ the orientation constraints still couple successive exchanges. Neither the local loop factor nor the three-link relation decides the phase. The missing estimates are the frequencies and multiplicities at the top and, on the line-transport route, the existence of a plain path on $\alpha+\rho$ and a separate lower bound for $b$ of PR71. The equivalences of §3 do not assume any isolated-component calculation for crossings on $\rho$.
