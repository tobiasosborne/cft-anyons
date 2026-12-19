# Can the two Haagerup lifts be joined by biunitary crossings?

*19 December 2026. PR75, by GPT-6.2 Sol. Proposed.*

**Result.** In $\mathcal H_3$ take $X=1\oplus r_0\oplus r_1\oplus r_2$ and a single strand $\rho=r_0$. The biunitary crossings in the connected component of any of the six vacancy-preserving central lifts $1\oplus d_i$ are exactly its independent incoming and outgoing phase changes on the summands of $X$. These six components are distinct. The simple central lift $b$ couples the vacancy to the other summands, placing its crossing in a seventh component. This obstruction uses the two unitarities alone.

## 1. The two orientations of a crossing

**Inputs.** Use the fusion rules, real transparent associators and crossing of $b$ from [HJ10 §2](../haagerup-overlap.md#2-a-small-crossing-table). The two types of lift and their common underlying object are [L26 §3](../central-blocks.md#3-haagerup). Use the explicit vacancy-preserving crossings from [HJ20 §§1–3](../haagerup-lift.md#1-the-table). Write $D(q)$ for the crossing of $1\oplus d_i$ from that table, with $q=e^{2\pi i a/13}$ and $a\in\{1,3,4,9,10,12\}$. Write $d=(3+\sqrt{13})/2$ for the dimension of $\rho$, $d_t$ for the dimension of a simple label $t$, and $\nu$ for the vacuum summand $1=g_0$ of $X$. Use the symmetric standard cups for the self-dual summands of $X$ and for $\rho$.

A crossing is $R\colon X\rho\to\rho X$. Its coefficients $R^t_{ij}$ have input index $i$ and output index $j$ in the $t$-block. To bend in $X$, prepend the standard $X^*,X$ cup and append the $X,X^*$ cap, obtaining $B_X(R)\colon\rho X^*\to X^*\rho$. Say $R$ is biunitary if both $R$ and $B_X(R)$ are unitary. Let $B_\rho(R)\colon\rho X\to X\rho$ be the opposite bend, using the symmetric standard $\rho$ cup and cap.

**Output PR75.1.** With
$$
  \widetilde R^v_{ij}
    =\sum_t \sqrt{d_t/d_v}\,F(i,\rho,j;\rho,t,v) R^t_{ij},
  \tag{1}
$$
the $v$-block of $B_X(R)$ is the transpose of $\widetilde R^v$. The entry of $B_\rho(R)$ from $i$ to $j$ at total $v^\vee$ is also $\widetilde R^v_{ij}$. The six blocks of each crossing have sizes $1,1,1,4,3,3$ in the order $g_0,g_1,g_2,r_0,r_1,r_2$.

**⟨1⟩1.** The $X$-bend has coefficient (1) with input $j$ and output $i$.

**Proof.** Identify $i,i^\vee$ and $j,j^\vee$ using their standard cups. These may be taken as $\sqrt{d_i}$ and $\sqrt{d_j}$ times the chosen unit-channel inclusions because the corresponding $F(i,i,i;i,1,1)$ and $F(j,j,j;j,1,1)$ entries are $1/d_i$ and $1/d_j$ in HJ10. Begin in the $v$-channel of $\rho j$. In the $i,i,\rho,j$ tree the insertion and first recoupling contribute $\sqrt{d_i} F(i,i,v;v,1,\rho)$. Switch from $i(\rho j)_v$ to $(i\rho)_t j$ by the inverse of the real orthogonal associator and apply $R^t_{ij}$. Recouple to the $j,j$ cap with coefficient $F(\rho,j,j;\rho,t,1)\sqrt{d_j}$. The two cup associator entries are $\sqrt{d/(d_i d_v)}$ and $\sqrt{d_t/(d\,d_j)}$, respectively, by HJ10 §2. Their product with the cup and cap factors gives (1).

**⟨1⟩2.** The $\rho$-bend from $i$ to $j$ at total $v^\vee$ also has coefficient (1).

**Proof.** Insert a $\rho$ cup after $i$, apply $R$ to the first two factors of $i\rho\rho$, and evaluate the initial $\rho$ against the left $\rho$ of $\rho j\rho$. The three recouplings give
$$
 d\sum_t F(i,\rho,\rho;i,t,1)
          F(\rho,j,\rho;i,t,v^\vee)
          F(\rho,\rho,v^\vee;v^\vee,1,i)R^t_{ij}.
$$
The two cup recouplings give the factor $\sqrt{d_t/d_v}$ after multiplication by $d$, by HJ10 §2. The middle entry equals $F(i,\rho,j;\rho,t,v)$. When an edge is invertible use the HJ10 entries directly. When all edges are noninvertible, let $i=r_a,\ j=r_b,\ t=r_k,\ v=r_m$. The entries on the two sides are $A_{a+b,k+m}$ and $A_{-a-b,k+m-a-b}$, equal by the HJ10 table. Fusion allows $v^\vee$ on the opposite orientation by duality.

**⟨1⟩QED.** The sizes follow from the fusion rules. Invertible total $g_a$ only allows $r_a$ and $r_{-a}$ on the two sides. Each $r_m$ allows all three $r_a$, and $r_0$ also allows $\nu$.

## 2. A neighborhood of the vacancy-preserving endpoint

**Inputs.** Use §1 and the norm topology on $\operatorname{Hom}(X\rho,\rho X)$. Let $M$ and $\widetilde M$ denote the $3\times3$ occupied submatrices of $R^{r_0}$ and $\widetilde R^{r_0}$. Let $R^{(2)}=(1_\rho\otimes R)(R\otimes1_\rho)$, with associators understood.

**Output PR75.2.** Every biunitary sufficiently close to $D(q)$ preserves the vacancy. At $D(q)$ every singular value of $M-\widetilde M$ is $2|\sin(2\pi a/13)|$. Independent incoming and outgoing diagonal unitary phases on $X$ preserve biunitarity and this vacancy neighborhood property.

**⟨1⟩1.** Write $R^{r_0}=\left(\begin{smallmatrix}c&u^*\\v&M\end{smallmatrix}\right)$ with $u,v$ columns. Then $\widetilde R^{r_0}=\left(\begin{smallmatrix}c&u^*\\v&\widetilde M\end{smallmatrix}\right)$.

**Proof.** When $i=\nu$ or $j=\nu$, the only allowed total is $r_0$. The sum in (1) contains just the coefficient of $R^{r_0}_{ij}$ with multiplier one.

**⟨1⟩2.** Biunitarity implies $(M-\widetilde M)u=0$ and $v^*(M-\widetilde M)=0$.

**Proof.** By §1, $R^{r_0}$ and $\widetilde R^{r_0}$ are unitary. Subtract the lower-left equation of their products with their adjoints on the right, and the upper-right equation of their products with their adjoints on the left. The terms involving $c$ cancel by step 1.

**⟨1⟩3.** At the central endpoint $D(q)$, $\widetilde M=\overline{M}$.

**Proof.** For the standard cup $\eta\colon1\to\rho^2$, naturality of the central half-braiding gives $R^{(2)}(1_X\otimes\eta)=\eta\otimes1_X$. Cancel the second crossing. Apply the $\rho$ cap to the initial $\rho$ and the left output $\rho$ to mate both sides. The left side becomes $B_\rho(R)$, and on the right the zigzag gives $R^*$. By §1 this says $\widetilde M=M^*$ at the self-dual total $r_0$. The occupied $r_0$ block of HJ20 has entries depending on the sum of input and output indices, so $M$ is symmetric.

**⟨1⟩4.** For $D(q)$, the matrix $q M$ is real orthogonal, and $M-\widetilde M$ is invertible.

**Proof.** Multiply the first row of the HJ20 table (1) by $q$. Its entries are real linear combinations of $q+q^{-1}, q^3+q^{10}, q^6+q^7$. These sums are real because $q^{13}=1$ and $|q|=1$. The sum-of-indices prescription gives the same property for the whole occupied $r_0$ block. This block is unitary by HJ20, with the vacancy decoupled. Set $O=qM$. By step 3, $M-\widetilde M=(q^{-1}-q)O$, so every singular value has the stated positive value.

**⟨1⟩QED.** By continuity and steps 2 and 4, every sufficiently near biunitary has $u=v=0$. Incoming and outgoing phases multiply each $R^t_{ij}$, and by (1) each $\widetilde R^t_{ij}$, by the same pair of phases indexed by $i,j$. These changes are left and right diagonal unitaries on each block. They preserve the singular values of $M-\widetilde M$ at every phase change of $D(q)$.

## 3. Isolation in the occupied equations

**Inputs.** Work in the vacancy-preserving locus of §2 on $X_{\mathrm{occ}}=\bigoplus_{a\in\mathbb Z/3}r_a$. Write $p_a$ for the coefficient at total $g_a$ and $M_m[a,b]$ for the occupied coefficient from $r_a$ to $r_b$ at $r_m$. All fusion indices in this section are modulo three. Let $D$ be the occupied part of any $D(q)$. The exact calculation is [scripts/biunitary_certificate.py](../../scripts/biunitary_certificate.py), using the associator and crossing expressions of HJ10 and HJ20.

**Output PR75.3.** In a neighborhood of $D$, every occupied biunitary is obtained from $D$ by phases on the incoming and outgoing occupied summands.

**⟨1⟩1.** The occupied bend is the linear map $T$ given by
$$
 \begin{split}
 \widetilde p_a&=p_a/d+\sum_k M_k[a,-a],\\
 \widetilde M_m[a,b]&=\mathbf 1_{a+b=0}\,p_a/d
                 +\sum_k A_{a+b,k+m}M_k[a,b].
 \end{split}                                                       \tag{2}
$$
The occupied biunitary equations are the unitarities of all six input blocks and all six bent blocks.

**Proof.** Substitute HJ10 §2 into (1). When both intermediate totals are invertible, the factor is $1/d$. When one is invertible, the dimension ratio changes $1/\sqrt d$ to $1$ or $1/d$ according to the order displayed in (2). For both totals noninvertible use $A_{-a-b,k+m-a-b}=A_{a+b,k+m}$ from §1 step 2. Both bend indices are on the occupied summands.

**⟨1⟩2.** Near $D$, every occupied crossing $E$ can be put in the slice
$$
 \operatorname{Im}\big(E^{r_0}_{r_a r_b}\overline{D^{r_0}_{r_a r_b}}\big)=0,\qquad
 (a,b)\in\{(0,0),(0,1),(0,2),(1,0),(2,0)\},                        \tag{3}
$$
by diagonal phases that tend to one as $E\to D$.

**Proof.** Each entry of $D$ used here is nonzero, as checked at all reductions in step 4 below. For $E$ close to $D$, set the first incoming phase to one and choose the three outgoing phases to align the first row. Then choose the remaining two incoming phases to align the rest of the first column. Use the positive branch in each real alignment.

**⟨1⟩3.** In the 60 real coordinates of $Z=E-D$ the occupied biunitary and gauge equations take the form
$$
       LZ+Q(Z,Z)=0.                                                \tag{4}
$$
The entries in $LZ$ are $ZD^*+DZ^*$ blockwise, $T(Z)T(D)^*+T(D)T(Z)^*$ blockwise, and (3) on $Z$. The real bilinear map is $Q(Z,Z')=(ZZ'^*,T(Z)T(Z')^*,0)$.

**Proof.** The six occupied blocks have $3+3\cdot9=30$ complex entries. Expand their Gram matrices and those of their bends using (2). The constant terms are the identity because $D$ is biunitary. The five gauge constants are zero.

**⟨1⟩4.** There is a reduction of the coefficients at $157$ for every $D(q)$. At every such reduction, $L$ has 56 pivots. After eliminating the corresponding coordinates by the pivot equations, the residual system has zero linear and quadratic parts modulo $157$. Its cubic parts have rank four. Their degree-six monomial multiples span the 220 monomials of degree nine in the four free coordinates.

> **⟨2⟩1.** Every relevant exact algebraic coefficient admits a reduction among the specializations checked in the certificate.
>
> **Proof.** Put $s=\sqrt{13}$, $v_0=\sqrt{6+6s}$ and take the number field generated by $s,v_0,q,\mathrm i$. These generators are algebraic integers. Choose a maximal ideal above the prime $157$ in its ring of integers. Such an ideal exists because $1/157$ is not integral, so the ideal generated by $157$ is proper. The explicit denominators in HJ10 and HJ20 divide products of $2,3$ and $d$. Here $d^{-1}=d-3$ is integral. Converting complex entries to their real and imaginary coordinates can also divide by $\mathrm i$, a unit. Thus these denominators are invertible at the chosen prime. The possible residues are $s=\pm22$, $v_0=\pm74$ if $s=22$ and $v_0=\pm38$ if $s=-22$, and $\mathrm i=\pm28$. For $s=22$ the residues of $q$ are $39,46,93,99,130,153$. For $s=-22$ they are $14,16,67,75,101,108$. Each list exhausts the roots of the relevant polynomial over the residue field, since the listed roots already give distinct roots up to its full degree, including the degree-six polynomial in HJ20 §2. The script checks the sizes of these root sets and covers all $2\cdot2\cdot2\cdot6=48$ choices. It also checks that the five gauge entries have nonzero squared norms at every choice, so they are nonzero in the exact field.
>
> **⟨2⟩2.** The modular cubic calculation gives the jet of the implicit solution of the pivot equations.
>
> **Proof.** Use Gaussian elimination on $L$, carrying the row operations on an adjoining identity. Denote the resulting row operation by $U$, with $U_{\rm p}$ and $U_{\rm f}$ its pivot and residual rows. For the four free coordinates $y$, let $Z_1(y)$ be the linear vector with free entries $y$, determined on the pivot entries by $U_{\rm p}LZ_1=0$. Let $Z_2(y)$ have free entries zero and pivot entries $-U_{\rm p}Q(Z_1,Z_1)$. These are the first two homogeneous parts of the implicit solution since the pivot columns of $U_{\rm p}L$ form the identity. Higher parts have free entries zero and hence vanish under $U_{\rm f}L$. The quadratic residual is $U_{\rm f}Q(Z_1,Z_1)$. The cubic residual is $U_{\rm f}(Q(Z_1,Z_2)+Q(Z_2,Z_1))$.
>
> **⟨2⟩3.** The ranks, vanishing and monomial span have the stated values.
>
> **Proof.** In the certificate, `residual_cubics` constructs (4) from (2) and performs the reductions of step 2 in $\mathbb F_{157}$. It checks the unitarities at $D$ and the 56 pivots, asserts the zero residual for each of the ten quadratic monomials, and finds four pivots in the matrix on the twenty cubic monomials. For each of the 48 specializations in step 1, `check_degree_nine` multiplies those four rows by the 84 monomials of degree six. The resulting $336\times220$ matrix has rank 220 by Gaussian elimination modulo $157$. Run `python3 -B -m scripts.biunitary_certificate` to reproduce the calculation.
>
> **⟨2⟩QED.** Use steps 1–3. Each divisor used by elimination is a nonzero pivot in the specialization. It is a unit if the same row operations are performed in the local coefficient ring before reducing.

**⟨1⟩5.** The solution $Z=0$ of the real equations (4) is isolated.

> **⟨2⟩1.** Perform the row choices from step 4 over the local coefficient ring. Solve the 56 pivot equations by the real analytic implicit function theorem. The residual real analytic function $g(y)$ in four coordinates has Taylor coefficients in the local coefficient ring and reduces formally to the residual system of step 4.
>
> **Proof.** Repeating the same row operations makes the pivot submatrix exactly the identity over the local ring. The free variables are $y$ and the pivot equations have a unique real analytic solution near zero with zero constant. Its Taylor coefficients are recursively obtained by the pivot equations, degree by degree, with the identity as the coefficient of the unknown part. The recursion involves only ring operations and commutes with reduction. The same holds after substituting into the residual equations.
>
> **⟨2⟩2.** For every $N\ge0$, the truncated quotient of the residual equations modulo $157$ has dimension at most $\binom{12}{4}=495$.
>
> **Proof.** Work modulo monomials of degree $N+1$ in the four free coordinates. By step 4, the modular residual $g$ starts in degree three and the cubic parts of its components generate every degree-nine monomial by homogeneous degree-six multiplication and addition. Each monomial of degree at least nine is divisible by one of degree nine. In the quotient, the corresponding relation replaces that monomial by terms of higher degree, since the discrepancy from the prescribed cubic part has higher order. Iterate until truncation. Thus monomials of degrees zero through eight span, giving the count.
>
> **⟨2⟩3.** The real truncated quotient has the same upper bound for every $N$.
>
> **Proof.** Write the span of truncated monomial multiples of the residual components in the monomial basis through degree $N$. The entries of this finite matrix lie in the local coefficient ring by step 1. Every nonzero minor of its reduction is nonzero in characteristic zero. The real rank is at least the modular rank, giving the bound by step 2.
>
> **⟨2⟩4.** There is an integer $n\ge1$ such that, for each coordinate $y_j$, the power $y_j^n$ equals a polynomial linear combination of components of $g(y)$ plus $O(|y|^{n+1})$ near zero.
>
> **Proof.** The truncated quotient dimensions over the reals are nondecreasing by the natural surjections as $N$ increases. By step 3 a consecutive pair at degrees $n,n-1$ has equal dimension. The kernel of that surjection is generated by the degree-$n$ monomials, so all of them belong to the residual ideal modulo degree $n+1$. The linear combinations can be taken polynomial by truncation, and the analytic remainders have the stated order.
>
> **⟨2⟩QED.** If $g(y)=0$ and $y$ is small, choose a coordinate of maximal absolute value. By step 4, $(|y|/2)^n\le C|y|^{n+1}$ with a constant uniform over the four choices. This forces $y=0$ sufficiently near zero. The pivot coordinates vanish by uniqueness in step 1.

**⟨1⟩QED.** By step 2, any occupied biunitary sufficiently near $D$ can be put in the slice (3) while staying near $D$. It then equals $D$ by step 5. Conversely the incoming and outgoing phases preserve the two unitarities by §2.

## 4. The connected component and the cup constraint

**Inputs.** Use §§1–3. Take the HJ10 crossing $R_b=e_\rho^b$ on the same $X$. Allow any unitary identifications of the two underlying objects with $X$.

**Output PR75.4.** The independent incoming and outgoing phase orbit of $D(q)$ is its full connected component in the space of biunitary crossings. The six phase orbits are distinct. Neither $R_b$ nor any independent incoming and outgoing phase change of $R_b$ lies in them. A path that also transports the two-site unit projection consequently cannot join these endpoints.

**⟨1⟩1.** There is a neighborhood of $D(q)$ in the biunitary space contained in its phase orbit.

**Proof.** By §2 every sufficiently near biunitary preserves the vacancy. Its occupied crossing lies in the occupied phase orbit by §3. The coefficient on the vacancy is a unit scalar, because the whole crossing is unitary. This scalar can be changed independently by a phase on the vacancy.

**⟨1⟩2.** The phase orbit is open, closed and connected in the biunitary space.

**Proof.** Translation by a phase change is a homeomorphism of the biunitary space by §2. Thus step 1 applies at every point of the orbit, making it open. It is the continuous image of the compact connected torus of incoming and outgoing phases, making it closed in the norm topology and connected.

**⟨1⟩3.** The crossing of $b$ has a nonzero entry between the vacancy and each occupied label in the $r_0$-block.

**Proof.** Their common coefficient is $\sqrt{(11\sqrt{13}-39)/2}>0$ in HJ10 §2. Phase changes multiply these entries by unit scalars, preserving nonvanishing. All orbit points of $D(q)$ preserve the vacancy.

**⟨1⟩4.** The phase orbits of distinct $D(q)$ are disjoint.

**Proof.** The entry $M_0[0,0]$ at total $r_0$ and the scalar $p_0$ at total $g_0$ both have input and output label $r_0$. Their ratio $K(q)=M_0[0,0]/p_0$ is invariant under the phase action. By §2 step 4, $M_0[0,0]$ is $q^{-1}$ times a real number. It is nonzero by §3 step 4. Since $p_0=q^{-2}$ by HJ20, $K(q)/\overline{K(q)}=q^2$. The square map is injective on the thirteenth roots of unity.

**⟨1⟩QED.** By steps 2–4 the six orbits are distinct components and all exclude $b$. Since $X$ is multiplicity-free, changing a unitary identification of either underlying object with $X$ only changes phases on its summands. The cup-projection condition $R^{(2)}(1_X\otimes P_1)=(P_1\otimes1_X)R^{(2)}$ cuts out a subset of the same biunitary space. The exclusion also applies when the strand of opposite orientation has its own independent crossing, provided the $\rho$ crossing itself satisfies both unitarities of §1 at every parameter and has the stated endpoints.

## 5. The cup constraint within a component

**Inputs.** Use §§1–4, the standard cup $\eta\colon 1\to\rho^2$ from §2 and the projection $P_1=\eta\eta^*/d$. On the component of $D(q)$ write $R^t_{ij}=u_i v_j D(q)^t_{ij}$ for incoming and outgoing phases $u_i,v_j$.

**Output PR75.5.** The connected component of $D(q)$ among the biunitaries satisfying the cup-projection condition consists of these phase changes with $u_i v_i$ constant on the three occupied labels. The vacancy phase is independent. For exact transport of the cup itself, the connected component consists of diagonal conjugations on the occupied labels and the original crossing on the vacancy.

**⟨1⟩1.** The projection condition holds exactly when $B_\rho(R)=R^*(1_\rho\otimes W)$ for some unitary $W\in\operatorname{End}(X)$.

**Proof.** The maps $1_X\otimes\eta/\sqrt d$ and $\eta/\sqrt d\otimes1_X$ are isometries with the two projection ranges. Because $R^{(2)}$ is unitary, it intertwines the projections exactly when the two cup maps are intertwined up to a unitary $W$ on $X$. This says $R^{(2)}(1_X\otimes\eta)=(\eta\otimes1_X)W$. Cancel the second crossing and mate both sides as in §2 step 3. Mating is invertible by the conjugate equations. Exact cup transport means $W=1_X$.

**⟨1⟩2.** On the phase orbit of $D(q)$, the condition in step 1 holds precisely when $\lambda=u_i v_i$ is independent of the occupied label $i$. The values of $W$ are $\lambda^2$ on the occupied part and $(u_\nu v_\nu)^2$ on the vacancy.

**Proof.** Since $X$ is multiplicity-free, write $w_i$ for the scalar of $W$ on $i$. At the central endpoint $B_\rho(D(q))=D(q)^*$ by cup naturality, as in §2 step 3. The two sides of the condition in step 1 multiply each entry of that common matrix with input $i$ and output $j$ by $u_i v_j$ and $w_i\overline{u_jv_i}$, respectively. If the entry is nonzero, equality is equivalent to $(u_i v_i)(u_j v_j)=w_i$. Every occupied entry at total $r_0$ is nonzero by the first-row nonvanishing of §3 step 4 and the sum-of-indices prescription of HJ20. The constraint for one occupied input therefore makes $u_jv_j$ constant over occupied $j$. For any choice with this constant, all occupied constraints are satisfied by $w_i=\lambda^2$. The remaining nonzero vacancy entry requires $w_\nu=(u_\nu v_\nu)^2$.

**⟨1⟩QED.** The projection-compatible phase changes in step 2 are the continuous image of a torus, parameterized by the occupied phase $\lambda$, the vacancy phase $u_\nu v_\nu$, and the three outgoing occupied phases, with incoming occupied phases fixed by $\lambda$. This image lies in the same component as $D(q)$ and the full component cannot leave the orbit by §4. For exact transport, the two phase values are each in $\{1,-1\}$ by steps 1–2. They are continuous on the orbit because each is a ratio of corresponding nonzero diagonal entries to those of $D(q)$. The component of $D(q)$ therefore has both values one, leaving the connected set of diagonal conjugations.

## 6. A uniform defect along a path of morphisms

**Inputs.** Use the phase orbits from §4 and the finite-dimensional operator norm. For any crossing morphism $R$ set
$$
 \Delta(R)=\max\big\{\|R^*R-1\|,\ \|B_X(R)^*B_X(R)-1\|\big\}.
$$

**Output PR75.6.** There is an $\epsilon>0$ such that every continuous path of crossing morphisms from any phase change of $D(q)$ to any phase change of $R_b$ has $\max\Delta(R)\ge\epsilon$, uniformly in the six $q$. The proof gives existence of the bound without calculating a value.

**⟨1⟩1.** For each $q$ there is a positive radius $r_q$ such that the sphere of distance $r_q$ from the orbit of $D(q)$ contains no biunitary, and all phase changes of $R_b$ lie outside it.

**Proof.** By §4 the orbit is compact and relatively open in the biunitary space. Cover it by finitely many balls whose doubled balls meet the biunitary space only in the orbit. Hence some open neighborhood of fixed radius about the entire orbit also meets the biunitary space only there. The phase orbit of $R_b$ is compact and disjoint, so it has positive distance from the orbit of $D(q)$. Choose $r_q$ smaller than both positive radii.

**⟨1⟩2.** On that sphere the continuous function $\Delta$ has a positive minimum $\epsilon_q$.

**Proof.** The sphere about the compact orbit is closed and bounded in a finite-dimensional space, so it is compact. It is nonempty by continuity of distance along an affine path from $D(q)$ to $R_b$. The square block sizes in §1 ensure that $\Delta$ vanishes precisely on biunitaries. Step 1 therefore makes the minimum strictly positive.

**⟨1⟩QED.** Every path in the output crosses the sphere by continuity of its distance to the initial orbit. Use step 2 and take $\epsilon=\min_q\epsilon_q$.

**Scope.** The obstruction concerns a fixed $X$ and one crossed $\rho$ strand. It applies before imposing a compatibility equation with the interaction, including when a construction would impose it only on a two-step pair. Enlarging $X$, changing the crossed object or choosing other endpoint lifts changes the equations. No gap estimate or exclusion of such alternatives follows here.
