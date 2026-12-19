# Do the Haagerup branching bonds generate the physical words?

*19 December 2026. PR104, proposed.*

Two successive bonds recover the one-site vacancy projections on their three sites. A vacant site then lets a split followed by a merge resolve all four two-particle charges. For the coefficient-one bond, the only possible obstruction on longer intervals would be an entirely occupied vector on which every neighbouring cap and merge vanishes. The Haagerup associator excludes such vectors at six sites. The periodic translates consequently distinguish all simple central punctures.

## 1. Recovering the vacancy projections

**Inputs.** Use the fusion rules and real orthonormal splitting gauge of [HJ10 §2](../haagerup-overlap.md#2-a-small-crossing-table) for $\mathcal H_3$. Write $g_i=\alpha^i$, $r_i=\alpha^i\rho$, $\rho=r_0$, indices modulo three. Let $Y=1\oplus\rho$, $d=(3+\sqrt{13})/2$, and write $x,y,z,w$ for the four entries of the HJ10 table. Use the site vacuum inclusion $j$, the normalized cup $\beta=R/\sqrt d$, and the real isometry $f:\rho\to\rho^2$ of [A94.1](../trivalent-faces.md#1-four-diagrams). Include $i=j\otimes j$ and $\beta$ in $Y^2$. Write $l,r,f$ for the three copies of $\rho$ in $1\rho,\rho1,\rho\rho$, and put $v=(l+r)/\sqrt2$ and $a=(l-r)/\sqrt2$. A binary placement such as $101$ records the occupied sites in order. All algebras are unital complex star algebras, with independent access to the individual translates. Write $\mathcal D_n=\operatorname{alg}^*(T_{12},\ldots,T_{n-1,n})\subset\operatorname{End}(Y^n)$.

Take the [coefficient-one branching bond (1)](branching-bond.md#1-the-bond-and-the-measurement), a perturbation of [PR93 (1)](mobile-vacancy.md#1-the-bond-and-its-two-processes), $T=J+3H+q\otimes q/4+fv^*+vf^*$, with $q=jj^*-1/2$. In the bases $(i,\beta)$ and $(l,r,f)$ its two nonscalar blocks are
$$
 \begin{pmatrix}c&1\\1&c\end{pmatrix},\qquad
 \begin{pmatrix}-c&3&1/\sqrt2\\3&-c&1/\sqrt2\\1/\sqrt2&1/\sqrt2&c\end{pmatrix},\qquad c=1/16.
 \tag{1}
$$
On $r_1,r_2$ it has the scalar $c$. The same vacancy argument will also use the reflected bond of [PR103.4 step 1](branching-turn.md#4-a-rank-one-branching-turn-and-an-excluded-control), with scalar $1/4$ subtracted. Its two blocks and its other two scalars are
$$
 \begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 \begin{pmatrix}-1/4&s^2&s/2\\s^2&-1/4&s/2\\s/2&s/2&(x-1)/4\end{pmatrix},\qquad
 (y-1)/4,\ (z-1)/4,\qquad s=d^{-1/4}.
 \tag{2}
$$
Scalar subtraction does not change $\mathcal D_n$.

**Output PR104.1.** For either choice, $\mathcal D_3$ contains the three single-site vacancy projections. Consequently every interval of at least three cells has all its vacancy projections in its own bond algebra.

**⟨1⟩1.** Both local unit eigenlines $q_\pm$ of $(i\pm\beta)/\sqrt2$, the antisymmetric line $A=aa^*$, and both symmetric eigenlines in $\operatorname{span}(v,f)$ are isolated spectral projections of $T$. The upper symmetric projection $E$ has $\gamma=\langle v,Ev\rangle>1/2$. Each of $l,r$ is cyclic in the three-dimensional local $\rho$ block.

> **⟨2⟩1.** For (1), the symmetric matrix is $\left(\begin{smallmatrix}3-c&1\\1&c\end{smallmatrix}\right)$. Its upper eigenvalue is $>3-c>c+1$, and its lower lies strictly between $c-1$ and $c$.
>
> **Proof.** The nonzero off-diagonal puts the upper eigenvalue above the larger diagonal and the lower below the smaller one. Subtracting $(c-1)1$ gives positive first diagonal and determinant $3-2c>0$. The antisymmetric eigenvalue $-3-c$ is below $c-1$.
>
> **⟨2⟩2.** For (2), put $u=s^2$. The antisymmetric eigenvalue $-1/4-u$ is below the lower symmetric eigenvalue, which is below $(x-1)/4<(y-1)/4<(z-1)/4<0$. The upper symmetric eigenvalue is positive and all five nonunit entries or eigenvalues are in $(-1,1)$.
>
> **Proof.** From HJ10, $0.55<u<0.56$, $s<0.75$, $-0.54<x<-0.53$ and $x<y<z<1$. Subtracting the antisymmetric eigenvalue from the symmetric matrix gives first diagonal $2u$, determinant $u(2u+x/2-1/2)>0$. Its diagonals before subtraction are $u-1/4>0$ and $(x-1)/4<0$. Their absolute values plus $s/\sqrt2$ are both less than one. The unit eigenvalues are $\pm1$.
>
> **⟨2⟩QED.** In both cases the symmetric matrix has larger $v$ diagonal and nonzero off-diagonal, so $\gamma>1/2$ and both eigenvectors have nonzero $v$ component. Each of $l,r$ also has nonzero $a$ component. This gives cyclicity by spectral interpolation.

**⟨1⟩2.** The algebra $\mathcal D_3$ contains the full rank-one placement projections for $000$ at total $1$ and $001$ at total $\rho$.

> **⟨2⟩1.** On $q_{-,12}$, the map $X=q_{+,12}E_{23}q_{-,12}$ has scalar coefficient $-\gamma/4$ when site 3 is vacant and $\gamma/4-(1-\gamma)/(2d)$ when it is occupied, using the normalized $q_\pm$ vectors to identify the two copies of $Y$.
>
> **Proof.** $E_{23}$ preserves the first site, so the two terms in $(i\pm\beta)/\sqrt2$ contribute separately. For site 3 vacant only the $\beta$ term is mixed on sites 2 and 3. Its diagonal in the mixed placement is $\gamma/2$. For site 3 occupied the $i$ term is mixed and the $\beta$ term has both sites occupied. The latter is the normalized partial trace of $(1-\gamma)ff^*$ over site 2, giving $(1-\gamma)/d$ because $\mathrm{Tr}(ff^*)=d$ and $\rho$ is simple. The relative minus sign belongs to the $\beta$ term.
>
> **⟨2⟩2.** Each projection $q_{\pm,12}$ splits in $\mathcal D_3$ according to the occupation of site 3.
>
> **Proof.** Compress $X^*X$ to $q_{-,12}$ and $XX^*$ to $q_{+,12}$. The squared coefficients in ⟨2⟩1 are distinct because $\gamma>1/2$ and $d>1$ give $0<(1-\gamma)/(2d)<\gamma/2$. Use spectral calculus in each corner.
>
> **⟨2⟩QED.** In place of $E$ the cross term $q_{+,12}A_{23}q_{-,12}$ has coefficients $-1/4$ on vacancy and $1/4$ on occupation by the same two mixed diagonal entries, each $1/2$. On each spectator corner this supplies the off-diagonal matrix unit between the two $q_\pm$ lines. The projection onto their normalized sum is the $i$ projection with that spectator. This gives $000$ and $001$.

**⟨1⟩3.** All matrices on the total $1$ and total $\rho$ blocks belong to $\mathcal D_3$.

> **⟨2⟩1.** The $000$ vector is cyclic in the total $1$ block.
>
> **Proof.** Apply (1) or (2) to either vacant pair to obtain the cup at $110$ and $011$. From $011$, polynomials in $T_{12}$ give the placement $101$ and the occupied triple using step 1 with the last site as spectator. These five vectors exhaust the $1$ block by fusion.
>
> **⟨2⟩2.** The $001$ vector is cyclic in the total $\rho$ block.
>
> **Proof.** Step 1 gives $010$ and $011$ from bond 23 and then $100$ and $110$ from bond 12 applied to $010$. Bond 12 on $011$ gives $101$ and the occupied triple with left intermediate $\rho$. Bond 23 on $110$ gives the triple with right intermediate $\rho$. Bond 12 on $001$ and bond 23 on $100$ give the corresponding triples with intermediate $1$. These four triple vectors span the occupied triple space. In fact the minor of the right columns $1,\rho$ on the left rows $r_1,r_2$ has determinant $(z-y)/\sqrt d\ne0$ by HJ10, so those two columns are independent modulo the two left vectors. The other six vectors exhaust the one- and two-particle placements.
>
> **⟨2⟩QED.** If the algebra contains a rank-one projection onto a cyclic vector $\xi$ in a single simple-output space, products $B|\xi\rangle\langle\xi|C^*$ span that full matrix block and are supported there. Apply step 2 and the two substeps.

**⟨1⟩4.** On the complement of step 3 the algebra contains every placement projection with a vacancy.

**Proof.** The invertible outputs $g_1,g_2$ occur only on occupied triples, and neither local $\rho$ projection acts there. At total $r_1$ or $r_2$ the local $\rho$ projections have ranges spanned respectively by $011,101,f_L$ and $101,110,f_R$. Here $f_L,f_R$ are the fully occupied unit vectors with intermediate $\rho$ on the indicated side. Their overlaps are $y,z$ respectively, of absolute value $<1$ by HJ10. The intersection therefore consists exactly of $101$ in each of the two sectors. The meet of the two projections belongs to the algebra, as the spectral projection at one of their sandwich. The spectral projection onto the local $\rho$ block is the sum of its three projections from step 1. Restrict both local projections to the complement of step 3. Starting from the meet, polynomials from step 1 map $101$ isometrically to $011$ on bond 12 and to $110$ on bond 23, simultaneously at both totals. Multiply each such map by its adjoint to obtain the remaining placement projections.

**⟨1⟩QED.** Sum the placement projections where a given site is vacant, using steps 3–4. Tensor with identities on the rest of the interval to recover every site's projection.

## 2. Words on an interval

**Inputs.** Use §1 and the pair-projection generation theorem [PR73.4 steps 4–5](noninvertible-twist.md#4-a-rigidity-obstruction-and-the-haagerup-test) on pure $\rho$ words. Write $Q_n$ for the projection onto all placements with at least one vacancy. For the occupied object $\rho^n$, write $D_n$ for the common kernel object of the adjacent pair projections $P_1+P_\rho$, where $P_1,P_\rho$ are the unit and $\rho$ projections in $\operatorname{End}(\rho^2)$.

**Output PR104.2.** For either bond, $\mathcal D_n$ contains $Q_n\operatorname{End}(Y^n)Q_n$ for $n\ge3$. For (1) the full algebra $\operatorname{End}(Y^n)$ is generated for $n\ge6$, and for (2) it is generated for $n\ge3$. For (1), the common scalar subspace on entirely occupied states has underlying simple-output lines $g_1,g_2,r_1,r_2$ at three cells, just $\rho$ at four, just $1$ at five, and vanishes thereafter. This scalar subspace is the full orthogonal complement of the cyclic span of the vacancy corner at these lengths.

**⟨1⟩1.** With one available vacant position, all nearest occupied-pair charge projections belong to the algebra compressed to a specified placement.

**Proof.** By §1 we can compress a bond between placements to extract a single hop, cup, split or its adjoint and divide by its nonzero coefficient. A hop preserves the ordered occupied word by the unitors. Move the vacancy next to the desired pair of consecutive occupied strands. On $\rho\rho1$, split the last occupied strand and merge the first two, routing the vacancy back to its starting place by a hop. This gives $(f^*\otimes1_\rho)(1_\rho\otimes f)$ on the pair, with the other strands unchanged. Its four scalar entries are $1,x,y,z$ by HJ10, using the left and right intermediate $\rho$ for each total of $\rho^3$ which occurs in $\rho^2$. They are distinct, since $x<y<0<z<1$. Apply spectral calculus in the placement corner and conjugate by the hops used to relocate the vacancy.

**⟨1⟩2.** The algebra contains the entire vacancy corner for all $n\ge3$.

**Proof.** At each fixed placement with $k<n$ occupied sites, apply step 1 and PR73.4 steps 4–5 for $k\ge3$. At $k=2$ step 1 gives the full multiplicity-free algebra. The algebras at $k=0,1$ are scalar. Hops provide isometries between placements with the same $k$. Between $k$ and $k+1<n$ use a split of an occupied strand into a neighboring vacancy. On each total present at $k\ge1$ it is an isometry of that multiplicity space into the next. The support at each nonzero count persists by this inclusion. The unit is present at count zero and first reappears at count two, supplied by a cup. These links connect all placements and occupied counts at each total. Multiplying each nonzero link between two blocks by the matrix units already available in its domain and range gives all rank-one maps between those blocks. Taking products along the links and summing yields the corner.

**⟨1⟩3.** At three sites $D_3$ has one line at each of $g_1,g_2,r_1,r_2$.

**Proof.** For total $g_j$, the single left and right intermediates are $r_j,r_{-j}$, so the line passes both constraints exactly for $j=1,2$. For total $\rho$, the only candidates have left intermediate $r_1,r_2$. The minor in §1 step 3 / ⟨2⟩2 gives zero common kernel with the two prohibited right intermediates $1,\rho$. At total $r_1$ or $r_2$, a unit intermediate is forbidden by the fusion rules. In the left coordinates $r_1,r_2$, the two surviving lines have respective nonnormalized columns $(w,-z)$ and $(y,-w)$, each orthogonal to the right $\rho$ column by HJ10.

**⟨1⟩4.** At four sites $D_4$ has one line of total $\rho$ and lies through the triple-prefix totals $r_1,r_2$.

> **⟨2⟩1.** A possible vector has its triple prefix in $D_3$. Its last cap and merge can be tested independently for each first-pair intermediate $p=r_1,r_2$.
>
> **Proof.** The first two constraints give $D_3\otimes\rho$. In the left tree, let $q$ denote the triple-prefix total. Changing only the bracket on the last two sites uses $F(p,\rho,\rho;b,q,C)$, where $b$ is the four-site total and $C=1,\rho$ for the last cap and merge respectively. Multiply by the coefficient at $p$ of the prefix vector from step 3. Distinct $p$ give orthogonal components.
>
> **⟨2⟩2.** The test is injective for all four-site totals other than $\rho$.
>
> **Proof.** At $g_0$ there is no prefix column. At $g_j$ for $j=1,2$ the only column is $q=r_j$. The row $p=r_j,C=\rho$ gives respectively $w,-w$ by step 3 and the invertible-total HJ10 coefficient $1$. For totals $r_1,r_2$, order columns as $(g_j,r_1,r_2)$ at $r_j$ and rows as $(p,C)=(r_1,1),(r_1,\rho),(r_2,\rho)$ at $r_1$ and $(r_1,\rho),(r_2,1),(r_2,\rho)$ at $r_2$. Put $h=d^{-1/2}$. The HJ10 entries in ⟨2⟩1 give
> $$
> M_1=\begin{pmatrix}h^2&hw&hy\\h&wx&y^2\\0&-zy&-wz\end{pmatrix},\qquad
> M_2=\begin{pmatrix}0&wy&yz\\h^2&-hz&-hw\\h&-z^2&-wx\end{pmatrix}.
> $$
> Their determinants are $h^2 z\{w^2(1-x)-y^2(1-y)\}$ and $h^2(-y)\{w^2(1-x)-z^2(1-z)\}$. Both are positive since $x<y<0<z<w$ and $-y<w$ by the explicit HJ10 entries.
>
> **⟨2⟩QED.** At $\rho$ the columns are $r_1,r_2$ and only the rows $(r_1,\rho),(r_2,\rho)$ exist. The HJ10 test gives $w\left(\begin{smallmatrix}z&y\\-z&-y\end{smallmatrix}\right)$, of rank one. This and ⟨2⟩2 give the assertion.

**⟨1⟩5.** The object $D_5$ is one unit line, and $D_6=0$.

**Proof.** By step 4, the four-site prefix has total $\rho$, through a three-site total $p\in\{r_1,r_2\}$. At any five-site total $r_j$, a nonzero such prefix coefficient survives the last merge since $F(p,\rho,\rho;r_j,\rho,\rho)$ is a nonzero HJ10 table entry. Distinct $p$ cannot cancel. The only other five-site total is $1$. On it both last contractions are forbidden since neither $p$ nor $p\otimes\rho$ contains $1$. This gives the one line. At six sites the prefix of this line has total $1$ through a four-site total $\rho$. The last cap has recoupling $F(\rho,\rho,\rho;\rho,1,1)=1/d\ne0$. At greater lengths the occupied kernel remains zero because its six-site prefix must be in $D_6$.

**⟨1⟩6.** The orthogonal complement of the span of $\mathcal D_n Q_n$ is contained in $D_n$ inside the entirely occupied placement. For (1) it equals $D_n$.

**Proof.** Work in the direct sum of the simple-output multiplicity spaces. The complement reduces the algebra and lies in the entirely occupied placement because $Q_n$ belongs to the algebra. An adjacent cap or merge extracted as in step 1 takes the complement into a vacant placement and must therefore vanish on it. Its initial projection is $P_1$ or $P_\rho$. This gives containment. Conversely every vector in $D_n$ for (1) lies on the scalar $c$ part of each bond by (1), so its line reduces the algebra and is orthogonal to the cyclic span of $Q_n$.

**⟨1⟩7.** For (2) the algebra is already full at every $n\ge3$.

**Proof.** Compress each bond to the entirely occupied placement using its recovered projection. By (2) the four channel entries there are $0,(x-1)/4,(y-1)/4,(z-1)/4$. They are distinct, so PR73.4 steps 4–5 give the full matrix block on each total in $\rho^n$. If a total also occurs with fewer occupied sites, it occurs at $n-1$ by the split inclusions of step 2. A split from that count is a nonzero connection, giving the off-diagonal matrices with the vacancy corner by the same step. Every remaining total is confined to the occupied block already obtained.

**⟨1⟩QED.** For (1) use step 2 and the rank-one argument in §1 step 3, with all vectors in the vacancy corner as the starting subspace. By steps 5–6 its cyclic span is the entire space for $n\ge6$. The scalar complement follows from steps 3–6. Step 7 covers (2).

## 3. Cyclic words and central punctures

**Inputs.** Use either bond from §1, the [A1–A2](../annulus-lattice.md#2-results) operations on $K_{z,N}=\operatorname{Hom}(Fz,Y^N)$, and $N\ge7$ for (1) or $N\ge6$ for (2). Here $F:Z(\mathcal H_3)\to\mathcal H_3$ forgets the half-braiding. Every simple occurs in $Y^3$ by the fusion rules. Let $\mathcal B_N$ be the algebra generated by the common cyclic bond translates on $\bigoplus_z K_{z,N}$ with one copy per simple central $z$.

**Output PR104.3.** $\mathcal B_N=\bigoplus_z\operatorname{End}(K_{z,N})$. The full word algebra on a shorter interval is available after padding to six sites for (1) or three for (2). If the puncture list includes multiplicities, the commutant acts on those copies by the corresponding central intertwiner spaces.

**⟨1⟩1.** A common bond intertwiner $S:K_{z,N}\to K_{z',N}$ restricts on the subspace with a vacancy at any given cut to precomposition by a unique $h:Fz'\to Fz$, in that cut's coordinates. The same $h$ works at every cut.

> **⟨2⟩1.** In the cut immediately after site $j$, the subspace with site $j$ vacant is $\operatorname{Hom}(Fz,Y^{N-1})$. On it $S$ intertwines postcomposition by $\operatorname{End}(Y^{N-1})$.
>
> **Proof.** By §2 and A2 the bonds in the complementary arc generate its full word algebra. The vacancy mark is a local word by §1, so $S$ preserves that subspace between punctures. Identifying the vacant last site with $1$ yields the representations asserted.
>
> **⟨2⟩2.** The restriction is precomposition by a unique $h_j:Fz'\to Fz$.
>
> **Proof.** On each underlying simple summand $b$, commuting with the full matrices on $\operatorname{Hom}(b,Y^{N-1})$ leaves precisely a map on the dual source multiplicity space. Every simple $b$ occurs, so all these maps assemble uniquely into precomposition by $h_j$.
>
> **⟨2⟩QED.** On the subspace where consecutive sites $j,j+1$ are vacant, passing from the first cut to the second bends a unit, which acts by the unitors in A1. Consequently $h_j,h_{j+1}$ agree by precomposition on $\operatorname{Hom}(Fz,Y^{N-2})$. That word has full support, so the maps coincide. Iterate on the cyclic list of cuts.

**⟨1⟩2.** The common $h$ is a central morphism.

**Proof.** Use cuts just after sites 0 and 2, restricting these sites to vacancies and leaving site 1 arbitrary. Put $V=Y^{N-3}$. Passing from the first cut to the second bends site 1 and then a unit, so by A1 step 1 that comparison on the remaining word is the bend $L_Y:\operatorname{Hom}(Fz,YV)\to\operatorname{Hom}(Fz,VY)$ across the puncture. Step 1 gives $L_Y^{z'}(fh)=L_Y^z(f)h$ for every $f:Fz\to YV$. By the formula $L_Y=\gamma\beta\alpha$ in [A1 §3 step 1](../annulus-lattice.md#3-proofs), unbending says that every $g:\bar YFz\to V$ annihilates
$$
 (1_{\bar Y}\otimes h)e_{\bar Y}^{z'}-e_{\bar Y}^{z}(h\otimes 1_{\bar Y}).
$$
Full support of $V$ forces this morphism to vanish by resolving the output into simples. By multiplicativity of the half-braidings this intertwines their crossings on every power of $\bar Y$. Naturality with respect to the inclusions of summands then gives the identity on every object, since $\bar Y\simeq Y$ generates. Thus $h\in\operatorname{Hom}_{Z(\mathcal H_3)}(z',z)$.

**⟨1⟩3.** Every $S$ of step 1 equals precomposition by the central morphism $h$ on the entire punctured space.

**Proof.** Precomposition by $h$ intertwines all bonds by A1. The difference vanishes on the whole span of placements with a vacancy by step 1. In a fixed cut the internal bond translates generate $\operatorname{End}(Y^N)$ by §2. Postcomposing this algebra on the subspace with a vacancy spans the entire source space. Indeed $Y^{N-1}$ contains every simple, so each output multiplicity space in $Y^N$ is reached by postcomposition from its copy with last site vacant, including independently for each source multiplicity. The difference intertwines those internal bonds, so it vanishes on their span.

**⟨1⟩QED.** Steps 1–3 identify intertwiner spaces with the central morphisms. For one copy of each central simple these are exactly the diagonal scalars, giving the asserted algebra by the finite double commutant theorem. With several copies the same proof acts between each pair of copies. Every proper arc of length at least six for (1) or three for (2) has the full word algebra by §2 and A2. Pad a shorter one inside such an arc and use the identity tensor factors.

## 4. A finite criterion for other inputs

**Inputs.** In any unitary fusion category take $Y=1\oplus a$ with a specified vacancy, a fixed finite-range Hermitian bond and the interval algebras generated by translates supported within each interval. At some fixed length $b\ge2$, suppose the algebra contains the full vacancy corner and a finite family $C_\nu$ mapping the occupied placement into that corner, with zero common kernel there.

**Output PR104.4.** Every interval algebra of length $n\ge b$ equals $\operatorname{End}(Y^n)$.

**⟨1⟩1.** At length $b$ the full algebra is generated.

**Proof.** The complement of the cyclic span of the vacancy corner is entirely occupied and is in the common kernel of the $C_\nu$, as in §2 step 6. Thus rank-one products from the corner fill every block.

**⟨1⟩2.** At length $n>b$, the vacancy corner is available if the result holds at length $n-1$.

**Proof.** Full algebras on the $b$-site subintervals supply the marks and the adjacent vacancy hops at every position. They move any selected placement with a vacancy into the subspace with last site vacant. The preceding interval algebra and this last vacancy projection give every matrix unit on that subspace. Use the hops to transport the domain and range of each such matrix unit to the desired placements and sum over placements.

**⟨1⟩QED.** The maps $C_\nu$ acting on the first $b$ sites still have zero common kernel on the occupied placement, by tensoring with the remaining $a$ factors. Apply step 1 with the corner from step 2 and induct on length.

These are statements about invariant spaces for the **individual translated bonds**. The Hamiltonian is their sum, with energy eigenspaces and translation symmetry. Its spectral algebra, ground simplicity, scaled charged separation and the other analytic conditions of [PR1](principle.md#2-a-criterion-for-any-unitary-input) require separate arguments.
