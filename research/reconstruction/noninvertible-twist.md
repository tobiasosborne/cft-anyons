# Can a noninvertible line be inserted at energy of order $1/N$?

*19 December 2026. PR73, by GPT-6.3 Astra. Proposed.*

**A sufficient construction.** Interpolate two central crossings on the same underlying object. At intermediate parameters require unitarity in two directions and compatibility with the chosen local bond. Wind the line through the unit ground, advancing the parameter by one small step per site. The forward and backward trials cancel the linear energy cost. Unitarity of the bent crossing fixes the norm that reaches a desired puncture, even if its dimension is not one.

Section 3 gives an example with a noninvertible puncture and no nontrivial scalar grading. For Haagerup the initial and final lifts exist, but the path between them is an additional condition. Section 4 rules it out for the pure particle with a bond separating all four channels. The upper and lower bounds on a charged energy are separate problems.

## 1. Transport and the norm of the selected component

**Inputs.** In a unitary fusion category $\mathcal C$ use standard spherical duality, the trace inner product and the first-to-last bend $L_u$ of [A1 §§1–2](../annulus-lattice.md). Fix central objects $x,y$ with the same nonzero underlying object $X$ by a specified unitary identification. Write $e^x,e^y$ for their half-braidings. Use the same standard dual $\bar X$, cups $R_X:1\to\bar X X$, $\bar R_X:1\to X\bar X$ and corresponding dual crossings. For any central object $z$, let $K_z=\operatorname{Hom}(Fz,u^M)$, with simple resolutions as in [A70.1](../charged-spectators.md#1-the-finite-family). Use $K(v)$ for precomposition by a central arrow $v$. The strand $u$ need not contain the unit. It may be blocked into cells $Y=u^\ell$ when $\ell$ divides $M$.

Call a crossing $R:X u\to u X$ admissible here if it and the following bend are unitary:
$$
  R^\natural=(1_{\bar X u}\otimes\bar R_X^*)
                    (1_{\bar X}\otimes R\otimes1_{\bar X})
                    (R_X\otimes1_{u\bar X}):u\bar X\to\bar X u .       \tag{1}
$$
This symbol $R$ without subscript $X$ denotes a crossing, not a cup. Use $M$ such crossings $R_1,\ldots,R_M$ successively from left to right to form $W:Xu^M\to u^M X$. For $f\in K_1$ set
$$
    \Phi(W,f)=(1_{u^M}\otimes\bar R_X^*)
                   \big((W(1_X\otimes f))\otimes1_{\bar X}\big)
                                \in K_{x\bar y}.
$$
For $M\ge2$ write $W_{i,i+1}=(1_u\otimes R_{i+1})(R_i\otimes1_u)$. Define a map on two-site words $h\in\operatorname{End}(u^2)$ by
$$
 \mathcal F(R_i,R_{i+1};h)=
  d_X^{-1}\operatorname{ptr}_X^L
          \big(W_{i,i+1}^*(h\otimes1_X)W_{i,i+1}\big).                \tag{2}
$$

**Output PR73.1.** If $\|f\|=1$ then $\|\Phi(W,f)\|^2=d_X$. On its unit normalisation the expectation of the unwrapped bond $h$ at $i,i+1$ equals the expectation in $f$ of the word (2) at the same sites. For any central isometry $v:y'\to y$ the squared norm in the output component $x\overline{y'}$ before normalisation is exactly $d_{y'}$. In particular when $y$ contains the unit, that chosen copy gives a unit vector in $K_x$. If $R_1=e^x_u$, then
$$
    L_u^{x\bar y}\Phi(W,f)
                  =\Phi(W',L_u^1 f),                                 \tag{3}
$$
where the new list is $R_2,\ldots,R_M,e^y_u$.

**⟨1⟩1.** For any spectator word $V$ and $H\in\operatorname{End}(X V)$,
$$
 \operatorname{ptr}_X^L\big((R^*\otimes1_V)(1_u\otimes H)
                                     (R\otimes1_V)\big)
                   =1_u\otimes\operatorname{ptr}_X^L H .
$$

**Proof.** By the zigzag, $(1_{\bar X}\otimes R)(R_X\otimes1_u)=(R^\natural\otimes1_X)(1_u\otimes R_X)$. Substitute this and its adjoint in the definition of the left partial trace. The two bent crossings commute past $H$ on its separate factors and cancel by (1). For $R=e^z_u$ the bend is $(e^{\bar z}_u)^*$ by naturality of the central cup, so the endpoint crossings are admissible.

**⟨1⟩2.** Norm and unwrapped bond expectations have the claimed values.

> **⟨2⟩1.** Put $B=W(1_X\otimes f)$. For any word $A$ on $u^M$,
> $$
>        \langle\Phi,A\Phi\rangle=\operatorname{Tr}_X(B^*(A\otimes1_X)B).
> $$
>
> **Proof.** This is the isometric bend of the final $X$ leg, by the right partial trace and the conjugate equations in A1. In detail the inserted cap and cup give $\bar R_X\bar R_X^*$ on $X\bar X$. Tracing out the last $\bar X$ gives $1_X$. For $A=1$ use $W^*W=1$ and $f^*f=1$.
>
> **⟨2⟩QED.** For a bond at $i,i+1$, cancel the crossings after $i+1$ by unitarity. Express the trace in ⟨2⟩1 as the pairing against $f$ of the left partial trace over $X$. Apply step 1 successively to the first $i-1$ crossings. This leaves $d_X$ times (2) on the designated sites.

**⟨1⟩3.** For the component in the output, take the transpose of $v^*$ on the last leg as the isometry $\overline{y'}\to\bar y$. Its squared norm is $d_{y'}$.

**Proof.** Precomposition by this isometry on the last source leg inserts the projection $vv^*$ on the final $X$ of $B$ in the squared norm, by the transpose identity A1 (T) and step 2 / ⟨2⟩1. The resulting trace is
$$
     \operatorname{Tr}_X\big((1_X\otimes f^*)W^*
                          (1_{u^M}\otimes vv^*)W(1_X\otimes f)\big).
$$
Use step 1 on all $M$ crossings to obtain $\operatorname{Tr}_X(vv^*)=d_{y'}$. Here and below underlying central arrows are written without $F$ in word formulas.

**⟨1⟩4.** Equation (3) holds.

> **⟨2⟩1.** In the first-to-last bend the crossing of the return leg through $x$ cancels the first crossing of the list at the evaluation of $u$.
>
> **Proof.** Use $e^{x\bar y}_{\bar u}=(e^x_{\bar u}\otimes1_{\bar X})(1_X\otimes e^{\bar y}_{\bar u})$. The initial evaluation in $L_u$ meets $R_1=e^x_u$, with all subsequent crossings on the other legs. By naturality at $\operatorname{ev}_u$,
> $$
> (\operatorname{ev}_u\otimes1_X)(1_{\bar u}\otimes e^x_u)
>          (e^x_{\bar u}\otimes1_u)=1_X\otimes\operatorname{ev}_u .
> $$
>
> **⟨2⟩2.** The crossing through $\bar y$ adds $e_u^y$ at the final end.
>
> **Proof.** Naturality at the cup of $u$ and at the central cap of $y$ give
> $$
> \begin{split}
> (e^{\bar y}_{\bar u}\otimes1_u)(1_{\bar X}\otimes R_u)
>      &=(1_{\bar u}\otimes(e^{\bar y}_u)^*)(R_u\otimes1_{\bar X}),\\
> (\bar R_X^*\otimes1_u)(1_X\otimes(e^{\bar y}_u)^*)
>      &=(1_u\otimes\bar R_X^*)(e^y_u\otimes1_{\bar X}).
> \end{split}
> $$
> The first identity moves the remaining return-leg crossing to the end of the new word. The second moves it through the cap in $\Phi$. The intervening $R_2,\ldots,R_M$ have no leg on $\bar X$ or the appended $u$.
>
> **⟨2⟩QED.** The remaining cup and evaluation of $u$ give exactly $L_u^1f$ by A1. No crossing in the middle of the list was required to be natural.

**⟨1⟩QED.** Use steps 2–4 and the unitary central resolutions of A70.1. In particular (3) moves the original wrapped bond into the last unwrapped pair on the new list.

## 2. A finite path criterion

**Inputs.** Keep §1. On $M>4$ strands use $L_M=\sum_i h_{i,i+1}$ with a fixed Hermitian heat bond $h$ and the seam of A1–A2. Suppose its unit top $\Lambda_M$ is a common upper bound in every puncture, for instance by [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer) after a suitable grouping. On $x\bar y$ and $y\bar x$ use the same sum and subtraction. Let $x$ be simple and suppose $1\subset y$. Define
$$
  R^{[2]}=(1_u\otimes R)(R\otimes1_u).
$$
Assume a path of admissible crossings $R(s)$, $0\le s\le1$, with $R(0)=e^x_u$, $R(1)=e^y_u$, Lipschitz constant $L$ in operator norm, and
$$
              (h\otimes1_X) R(s)^{[2]}
                       =R(s)^{[2]}(1_X\otimes h).                    \tag{4}
$$
A finite sufficient certificate consists of a continuous piecewise rational matrix path in fixed fusion bases, with nonvanishing denominators on finitely many closed parameter intervals, satisfying the endpoint equalities, unitarities and (4). Piecewise polynomial identities after clearing denominators suffice for those equations. An upper bound on the derivative norm on each piece gives $L$. For example one may bound derivatives entrywise by coefficient sums on $[0,1]$ and a positive lower bound for each denominator modulus, then use the finite matrix sizes.

**Output PR73.2.** With the actual unit subtraction,
$$
    0\le \Lambda_M-\max\operatorname{spec} L_{x,M}
                   \le \frac{4d_X\|h\| L^2}{M-1}.                   \tag{5}
$$
More generally, if $y$ contains a simple $y'$, there is such an upper bound on the deficit in $x\overline{y'}$ with $d_X$ replaced by $d_X/d_{y'}$. In this case no assumption $1\subset y$ is needed for that bound. The latter projection need not be simple. Grouping a fixed number of strands only changes the scale by a constant.

**⟨1⟩1.** With $A,B$ two points of the path,
$$
    \|\mathcal F(A,B;h)+\mathcal F(B,A;h)-2h\|
                                   \le 4\|h\|\|A-B\|^2 .
$$

> **⟨2⟩1.** Each diagonal value is $h$.
>
> **Proof.** Use (4), unitarity and the normalised partial trace.
>
> **⟨2⟩2.** The mixed difference with signs $+,+,-,-$ at $(A,B),(B,A),(A,A),(B,B)$ obeys the bound.
>
> **Proof.** In (2) write $H_B=(1_u\otimes B)^*(h\otimes1_X)(1_u\otimes B)$. Then $\|H_B-H_A\|\le2\|h\|\|A-B\|$. Before the normalised partial trace the difference is
> $$
>   (A\otimes1_u)^*(H_B-H_A)(A\otimes1_u)
>    -(B\otimes1_u)^*(H_B-H_A)(B\otimes1_u).
> $$
> Bound this by $2\|A-B\|\|H_B-H_A\|$. The normalised partial trace is a unital cup compression, hence contractive.
>
> **⟨2⟩QED.** Combine both substeps. No estimate on a second derivative is required.

**⟨1⟩2.** Choose a unit ground $f$ in the unit puncture which is an eigenvector of $L_u^1$, possible by A1–A2. Take the forward list $R_i=R((i-1)/(M-1))$ for $1\le i\le M$ and its reversal. For the two trials use $\Phi/\sqrt{d_X}$ with the endpoint labels in the respective orders. Their summed deficits are at most $4\|h\|L^2/(M-1)$.

> **⟨2⟩1.** The wrapped bond has its unit ground expectation in each trial.
>
> **Proof.** Apply PR73.1 (3). The last two entries in the shifted list are now equal to the terminal crossing. Use step 1 / ⟨2⟩1 and the unit shift eigenvector.
>
> **⟨2⟩2.** At the $M-1$ remaining positions the two lists pair opposite orders of the same two crossings.
>
> **Proof.** Pair position $i,i+1$ with $M-i,M+1-i$ in the reversal. The unwrapped expectation formula in PR73.1 and the unit shift eigenvector allow comparison on one fixed pair by A1. The difference from twice the original expectation is bounded by step 1 with $\|A-B\|\le L/(M-1)$.
>
> **⟨2⟩QED.** Sum the bounds, using the same subtraction for both trials.

**⟨1⟩QED.** Each deficit is nonnegative, so the same upper bound holds for the forward trial alone. The terminal summand projection commutes with the bond sum by [A70.1](../charged-spectators.md#1-the-finite-family) and naturality of A1 at central arrows. The projected weight is $d_{y'}/d_X$ by §1 step 3. Drop the nonnegative complementary deficit, divide by that weight and use the Rayleigh principle. Taking $y'=1$ gives (5).

## 3. A noninvertible flux with an exact positive gap in scaled units

**Inputs.** In $\mathrm{Rep}(S_3)$ write $g$ for a three-cycle, $s$ for a transposition, $\zeta=e^{2\pi i/3}$. Take the two-dimensional strand $u$ with basis $|+\rangle,|-\rangle$, $g$ diagonal with entries $\zeta,\zeta^{-1}$ and $s$ swapping the basis. Use $M=2N$ with $N$ even and sufficiently large. On neighbouring strands take the heat bond
$$
          h=|+-\rangle\langle-+|+|-+\rangle\langle+-| .
$$
Let $X$ have orthonormal basis $v_a$, $a=\pm1$, with $g$ acting trivially and $s$ swapping the two vectors. Take the two lifts with crossings, for any representation $W$ and $w\in W$,
$$
       e^x_W(v_a\otimes w)=g^a w\otimes v_a,\qquad
       e^y_W(v_a\otimes w)=w\otimes v_a .
$$
Use the elementary spin filling computation in [PR62.5 step 1](seed-estimates.md#5-controls-and-limits-of-the-test), with the boundary phase tracked below.

**Output PR73.3.** Here $x$ is simple of dimension two, $y$ contains the unit, and §2 applies. There is no nontrivial unitary tensor automorphism of the identity on this input category. With the common subtraction,
$$
 N(\Lambda_M-\max\operatorname{spec} L_{x,M})
       = 2N\csc(\pi/M)\big(1-\cos(2\pi/(3M))\big)
                       \longrightarrow 2\pi/9 .                     \tag{7}
$$
In a modified example the same pair of lifts and path construction coexist with an exact charged zero.

**⟨1⟩1.** The finite category and turn conditions hold.

> **⟨2⟩1.** The strand is irreducible, $u^2=1+\mathrm{sign}+u$, and $x,y$ have the asserted properties.
>
> **Proof.** The two distinct $g$ eigenlines of $u$ are exchanged by $s$. In $u^2$ the two mixed basis vectors give the trivial and sign lines, and the two equal signs give $u$. These are all three irreducibles by the dimension count $1+1+4=6$. Any scalar tensor character on $u$ must equal its square, thus equals one, and then fixes all three. The two displayed crossings are equivariant by $sgs=g^{-1}$, natural and multiplicative by the ordinary tensor action. A central endomorphism of $x$ must be diagonal on the two $v_a$ by the distinct actions of $g^{\pm1}$ on $u$, and scalar by $s$. For $y$ the symmetric unit vector gives the unit summand with trivial crossing.
>
> **⟨2⟩2.** The chosen bond is a word with the common top property.
>
> **Proof.** $h$ commutes with the two group generators on $u^2$. The cup is $|+-\rangle+|-+\rangle$, symmetric and standard by the zigzags. The defining turn of [A24 §1](../turned-strip.md#1-the-cut) sends $h$ to the sum of the two projections onto $++$ and $--$. This is positive and kills the cup.
>
> **⟨2⟩QED.** Use PR10 T-A with both bonds equal to $h$ and the site $u^2$.

**⟨1⟩2.** A rational path as in §2 exists.

**Proof.** Set $z(t)=(1+i\sqrt3(1-t))/(1-i\sqrt3(1-t))$. On $v_a\otimes|\sigma\rangle$ put
$$
          R(t)(v_a\otimes|\sigma\rangle)
                   = z(t)^{a\sigma}|\sigma\rangle\otimes v_a,
                   \qquad \sigma=\pm1 .
$$
The phase has unit modulus, is invariant under simultaneously reversing both indices, and $z(0)=\zeta$, $z(1)=1$. This verifies equivariance and the endpoint identities. The bend (1) takes $|\sigma\rangle\otimes\bar v_a$ to $\bar v_a\otimes|\sigma\rangle$ with the same phase. Both maps are unitary and their norms of differentiation are bounded by $2\sqrt3$. Two equal crossings act on spins by a phase depending just on the sum of their signs. This proves (4).

**⟨1⟩3.** The unit-ring maximum is $2\csc(\pi/M)$. In the $x$ puncture the operator is the restriction to $g$-invariant spin vectors of the same hopping sum with the wrapped bond conjugated by $g$ on the first spin.

> **⟨2⟩1.** The maximising ordinary spin vector is unique and $S_3$ invariant.
>
> **Proof.** PR62.5 step 1 gives the stated maximum with $p=M/2$ plus signs and a unique filling at this $M$. The total sign is zero so $g$ fixes it. In this fixed-$p$ basis the adjacent exchanges connect all configurations, so Perron–Frobenius gives a positive top vector. The permutation $s$ preserves the positive ray, hence fixes the unit vector.
>
> **⟨2⟩2.** The $x$ puncture identifies unitarily with the $g$-invariant vectors by $f\mapsto\sqrt2 f(v_1)$.
>
> **Proof.** Equivariance forces $g f(v_1)=f(v_1)$ and $f(v_{-1})=s f(v_1)$, which also suffice. The trace metric accounts for the factor $\sqrt2$. On this coordinate the first-to-last bend moves the first spin to the end with $g^{-1}$ acting on it, because $e^x_{\bar u}$ acts by $g$ on the dual leg. Thus the positive shift puts $g$ on the first spin. Use [A1–A2](../annulus-lattice.md#2-results).
>
> **⟨2⟩QED.** The unit space is the invariant subspace of the full spin space. Apply the two substeps, translating the last unwrapped pair once for the $x$ seam.

**⟨1⟩4.** In the $x$ puncture the maximum is $2\csc(\pi/M)\cos(2\pi/(3M))$.

**Proof.** The seam multiplies a forward hop across it by $\zeta^2$ and the reverse by its inverse. In the $p$-particle wedge of PR62.5 this multiplies the old boundary phase $(-1)^{p-1}$ by the same phase. Thus the momenta have an extra offset of $1/3$ or $-1/3$ of a grid spacing, depending on the direction convention. The $p$ momenta closest to zero are the same consecutive indices as before shifting, since the offset has modulus below $1/2$. Summing twice their cosines gives $2\sin(\pi p/M)\csc(\pi/M)\cos(2\pi/(3M))$. The maximum over all fillings is again at $M/2$, which is allowed by $g$ invariance.

**⟨1⟩QED.** Steps 1–4 give the positive example and (7) by Taylor expansion. For the other example use $u'=1\oplus u$ and extend $R(t)$ by trivial passage on the first summand. Both unitarities hold blockwise and the path preserves the summand labels. Use instead the heat bond $(P\otimes1+1\otimes P)/2$ for the projection $P$ onto that first summand. This obeys (4), and the top $M$ is an upper bound in every puncture. It is attained both in the unit and in $x$ since the underlying $X$ contains the ordinary trivial representation. Thus the path hypothesis alone does not imply a positive lower bound.

## 4. A rigidity obstruction and the Haagerup test

**Inputs.** Keep §2. Suppose $Y=u^\ell$ contains the unit and generates, and let $b_0$ be a positive integer with $Y^{b_0}$ containing all simples. Use [W13](../crossing.md#result) and the central averaging identity of [L6 §1](../tube-product.md#1-setting). For the application use $\mathcal H_3$, $u=\rho$, $\ell=2$ and the real associator of [HJ10 §2](../haagerup-overlap.md#2-a-small-crossing-table) as in [A94.1](../trivalent-faces.md#1-four-diagrams). Use the labels and fusion identities of [L26 §3](../central-blocks.md#3-haagerup), with $\Sigma$ the sum of all central simples. Put $D=d_\rho=(3+\sqrt{13})/2$.

**Output PR73.4.** If the internal copies of $h$ on $Y^{b_0+1}$ generate its whole endomorphism algebra as a unital star algebra, any continuous path in §2 forces $x\simeq y$. For Haagerup the two choices
$$
       x=b,\qquad y=1+d_j,\qquad
       F b=1+\rho+\alpha\rho+\alpha^2\rho=F(1+d_j)
$$
are inequivalent, for each of the six labels $d_j$ of L26. Any path as in §2 for these choices would give (5) for $b$ with $d_X=1+3D$. No such path is possible for a pure $\rho$ bond with four distinct eigenvalues. The obstruction uses equal-parameter compatibility, even without the second unitarity in (1).

**⟨1⟩1.** At a fixed parameter let $c=R(s)^{[\ell]}$ be the successive crossing of the $\ell$ strands of $Y$, and $c_j$ its iteration across $j$ cells. Under the generation hypothesis,
$$
             (T\otimes1_X)c_j=c_j(1_X\otimes T)
                    \quad(T\in\operatorname{End}(Y^j),\
                                           1\le j\le b_0+1).
$$

**Proof.** At $b_0+1$ cells, (4) gives the identity for every internal translated generator, by interchange on the remaining factors. Extend to the unital algebra using unitarity and self-adjointness of the generators. For smaller $j$ use $T$ padded on the right, cancel the later crossings and use faithfulness of padding, by partial tracing those factors.

**⟨1⟩2.** Up to an auxiliary unitary the crossing $c$ is the $Y$-component of an actual central lift, varying continuously along the path.

> **⟨2⟩1.** With a fixed unit inclusion $i:1\to Y$, write $c(1_X\otimes i)=i\otimes A$. Then $A$ is a unitary on $X$ and
> $$
>                   c(A\otimes1_Y)=(1_Y\otimes A)c.
> $$
>
> **Proof.** Apply step 1 to $ii^*$ for unitarity of the restriction. Use two cells with $j_L=i\otimes1_Y$ and $j_R=1_Y\otimes i$. The restrictions of $c_2$ to their input ranges are $(j_L\otimes1_X)c(A\otimes1_Y)$ and $(j_R\otimes1_X)(1_Y\otimes A)c$ respectively. Intertwine $j_R j_L^*$ by step 1 to equate the two remaining maps.
>
> **⟨2⟩QED.** Thus $c'=(1_Y\otimes A^*)c$ has trivial passage on $i$ and retains the intertwining identity at $b_0+1$ since its $j$th iterate differs by the outgoing factor $A^{*j}$. This also gives the test at $b+1$ for the least full-support power $b\le b_0$, by step 1 and the same outgoing factor there. W13 supplies the central lift, with its continuous formula on a fixed frame for each simple in the extension step. At the two path ends $A=1$ by centrality.

**⟨1⟩3.** The central isomorphism class is constant.

**Proof.** For two lifts on $X$, average $1_X$ by the categorical crossing average in [L3 §3](../tube-paths.md#3-proofs), the averaging lemma before its final Schur reduction. This is a central intertwiner, also for reducible lifts by resolving into simple pieces. It equals the identity for identical lifts. The average is a finite sum continuous in the two lists of simple crossings, so is invertible for sufficiently close parameters. Its unitary polar part gives a central unitary. Connectedness and step 2 give $x\simeq y$.

**⟨1⟩4.** In $\mathcal H_3$ the projection bonds for the four simple outputs in $\rho^2$ generate $\operatorname{End}(\rho^3)$ on three strands.

> **⟨2⟩1.** On each fixed simple output of $\rho^3$ the two sets of bond projections act irreducibly.
>
> **Proof.** At invertible output $g_i$ the left channel is uniquely $r_i$ by the fusion rules. At noninvertible output the two orthonormal channel bases have every allowed entry nonzero between them. For total $\rho$ this is the four-by-four matrix of A94.1 step 1. For total $r_1,r_2$ the matrices have entries from the corresponding row of the HJ10 table, all nonzero. An operator commuting with both sets is diagonal in each basis and the nonzero overlaps force all diagonal values to agree.
>
> **⟨2⟩2.** The irreducible blocks are pairwise inequivalent.
>
> **Proof.** The one-dimensional blocks are distinguished by the left channel. The total $\rho$ block has dimension four. In the other two, of dimension three, the trace of the product of the left and right channel-$\rho$ projections is $y_0^2$ or $z_0^2$, respectively, where
> $$
>     y_0=(5-\sqrt{13}-\sqrt{6(1+\sqrt{13})})/12,\qquad
>     z_0=(5-\sqrt{13}+\sqrt{6(1+\sqrt{13})})/12 .
> $$
> These differ by the HJ10 table.
>
> **⟨2⟩QED.** The generated finite star algebra is the full direct sum by the double commutant theorem on the direct sum of the multiplicity spaces.

**⟨1⟩5.** These projections generate every $\operatorname{End}(\rho^m)$ for $m\ge3$.

> **⟨2⟩1.** If the assertion holds at $m$, the algebra at $m+1$ contains the entire blocks with outputs already in $\rho^{m-1}$.
>
> **Proof.** The last unit projection is a positive scalar multiple of the last cup times cap. Preceding that cup on the output side by arbitrary endomorphisms on the first $m$ strands gives every map $\rho^{m-1}\to\rho^{m+1}$ by the rigidity bend. More explicitly these maps are $(A\otimes1_\rho)(1_{\rho^{m-1}}\otimes R_\rho)$ with $A\in\operatorname{End}(\rho^m)$. Products of such maps and adjoints span all the indicated blocks by decomposition into simples.
>
> **⟨2⟩2.** At $m=3$ the remaining outputs are $g_1,g_2$, and their full blocks are also obtained.
>
> **Proof.** Modulo the blocks of ⟨2⟩1, the first three strands act independently on the two multiplicity spaces, through their $r_1,r_2$ blocks. These are the unique predecessor labels at $g_1,g_2$, each with fusion multiplicity one. Use step 4 and subtract the already obtained blocks.
>
> **⟨2⟩QED.** Since $\rho^3$ and all subsequent powers have full support by the fusion rules, ⟨2⟩1 gives the rest by induction.

**⟨1⟩6.** The two indicated Haagerup lifts have equal double-crossing character against $b$, and equal products with $1+b$ in the fusion ring.

**Proof.** By L26 §3 the character on all four dimension classes is Galois conjugation of the dimension character, taking $D$ to $-1/D$. Thus $\chi_b(b)=D^{-2}=1-3/D=\chi_b(1+d_j)$. Also $(1+b)b=b+\Sigma=(1+b)(1+d_j)$ by L26 (2).

**⟨1⟩QED.** For a Hermitian bond with distinct eigenvalues the four projections are polynomials of that bond. Use steps 4–5 at $Y^3=\rho^6$ with $b_0=2$, then steps 1–3. The two lifts and their dimensions are those of L26, and $b$ is simple whereas the other lift contains the unit. Use step 6 for the two character and product checks.

**Why the lower bound is harder.** The first character cannot separate these endpoints. No interpolation is claimed for a degenerate Haagerup bond or for the two-orientation model of PR61. The open lower bound on $b$ is the one needed in [PR71.3](zero-algebra.md#3-haagerup-and-an-improvement-for-a-pointed-input) under that result's hypotheses.

## 5. Relaxing local commutation

**Inputs.** In §2 drop (4) and keep the path, its two unitarities and the two central endpoints. Write $\omega_M$ for the state on $\operatorname{End}(u^2)$ of the chosen unit ground $f$ in §2 step 2. Use the same homogeneous bond on all fine links. Put
$$
     g_M(s)=\omega_M\big(h-\mathcal F(R(s),R(s);h)\big),\qquad
     s_i=(i-1)/(M-1).
$$
The endpoints have $g_M(0)=g_M(1)=0$ by naturality. Write $\Delta_M^\pm$ for the two unscaled deficits of the **whole** normalised trials of §2 before selecting any channel.

**Output PR73.5.** The two-site comparison
$$
 \left|\Delta_M^++\Delta_M^--2\sum_{i=1}^M g_M(s_i)\right|
                      \le \frac{4\|h\| L^2}{M-1}                      \tag{8}
$$
holds. Thus $\sum_i g_M(s_i)\le C/M$ suffices for the projected $O(1/M)$ upper bound in §2. The two whole deficits are $O(1/M)$ exactly when that sum is $O(1/M)$. In any limit of the two-site states, $g_\infty(s)\ge0$ at every parameter. For the upper bound by these whole trials it is necessary that $g_\infty$ vanish everywhere.

There is a stronger obstruction under the following **additional** assumptions. On a fixed unbounded schedule use $N=M/\ell$ whole cells, with fixed $Y=u^\ell$ containing the unit and generating $\mathcal C$. Take the joint nonnegative energies $D_N=N(\Lambda_M-L_M)$ with the joint log-heat bound and joint preparation (I) of [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input). Assume a uniform scaled gap above the simple ground in the **unit** puncture. Suppose the forward whole trial, or a family of normalised states on the same puncture sum with the same asymptotic expectations on interior two-site words, has bounded scaled mean energy. For the latter alternative require the expectation differences to vanish for each fixed word placed at $i,i+1$ whenever $i/M\to s\in(0,1)$, including subsequences. For any limiting two-site ground density $\rho_*$ against the categorical trace, every crossing of the path must then satisfy
$$
                 (\rho_*\otimes1_X)R(s)^{[2]}
                    =R(s)^{[2]}(1_X\otimes\rho_*) .                 \tag{9}
$$
Thus the rigidity test of §4 applies with $\rho_*$ in place of $h$. In particular the pure Haagerup strand would require a repeated eigenvalue in every such limiting density. These assumptions do not include a joint gap or a continuum spectrum.

**⟨1⟩1.** Equation (8) holds.

**Proof.** Use the mixed difference of §2 step 1 / ⟨2⟩2 before replacing the two diagonal values. Their deficits are $g_M(s_i)+g_M(s_{i+1})$. At the wrap both diagonal values still give the original bond by centrality of the endpoints. Sum and use the zero endpoint values. Each whole deficit is nonnegative, so the equivalence and the projected bound follow as in §2 QED.

**⟨1⟩2.** For $M>4$, $g_M(s)\ge-4\|h\|/(M-3)$. If the sum bound holds, all its limiting functions vanish identically.

**Proof.** Use the list with the same central endpoints but every interior crossing equal to $R(s)$. Every interior link contributes $g_M(s)$ to the normalised deficit by §1. The two outer changes have deficits of modulus at most $2\|h\|$ each and the wrap costs zero. Nonnegativity gives the estimate. On any subsequence with convergent ground states on the two-site algebra the functions converge uniformly by finite dimensionality and (2). The average over the $s_i$ converges to the integral of the continuous limiting function. A zero integral and nonnegativity give the assertion. This argument requires small total cost for the specified whole trials, even if a particular projection might work by another method.

**⟨1⟩3.** Under the additional assumptions any state of bounded scaled mean energy has asymptotically the vacuum expectations on bounded words whose supports shrink to a point.

> **⟨2⟩1.** On a [PR2 V4](vacuum.md#4-the-intrinsic-local-net) extraction every weak compression limit of these words on the unit space is scalar.
>
> **Proof.** Obtain V3–V4 by [PR3 M2](overlap.md#2-a-test-on-finite-chains). A weak limit commutes with the unit restrictions of every arc avoiding the point with clearance by finite locality and strong implementation with adjoints on that exterior. Use [PR6 G2](puncture.md#2-operators-localised-at-a-point) just for $p=1$. Its steps 1–2 use V4 and the translation extraction of [A58.2](../spatial-lift.md#2-a-lift-to-the-real-line). Step 3 removes positive energies, and for this label the final step uses only the unit gap and separation. This is the unit case of the input check in [PR51.5 step 4](charged-order.md#4-tests-1-and-2-remove-charged-order).
>
> **⟨2⟩2.** On every fixed energy band the compressions differ in norm from the ground expectations times the band projections by $o(1)$.
>
> **Proof.** A contrary subsequence has a further extraction as in ⟨2⟩1 and a joint weak compression limit. On each slightly larger open arc about the point this limit belongs to the joint word algebra by [L83.3 (5)](../local-time-limit.md#3-a-net-extracted-from-finite-data). Its unit restriction is scalar by ⟨2⟩1, hence it is the same scalar jointly by V4 step 2. The scalar is the limit of the vacuum entries. Every fixed band lies within a fixed finite set of ordered coordinates by the heat bound, so entry convergence contradicts the assumed norm discrepancy. Simple resolutions extend this to fixed nonsimple inputs.
>
> **⟨2⟩QED.** A state with mean at most $C_0$ puts mass at most $C_0/E$ above energy $E$ by positivity. Removing that part costs at most $2\sqrt{C_0/E}+C_0/E$ on contractions by Cauchy–Schwarz. Use ⟨2⟩2, then send $E$ to infinity. A bounded number of fine sites fits into a bounded number of whole cells irrespective of alignment.

**⟨1⟩4.** For $0<s<1$, the state with density $\rho_*$ is invariant under $\mathcal F(R(s),R(s);\cdot)$.

**Proof.** Along the subsequence defining $\rho_*$ choose $i/M\to s$. For any fixed two-site test operator $H$, its forward trial expectation is $\omega_M(\mathcal F(R_i,R_{i+1};H))$ by §1 and shift invariance. Both crossings converge to $R(s)$. Apply step 3 directly or to the specified asymptotically agreeing states. Their limiting expectation is $\operatorname{Tr}(\rho_*H)$.

**⟨1⟩QED.** Let $W=R(s)^{[2]}$. Step 4 with $H=\rho_*$ gives
$$
 \operatorname{Tr}\big((1_X\otimes\rho_*)W^*(\rho_*\otimes1_X)W\big)
                                       =d_X\operatorname{Tr}(\rho_*^2).
$$
Both factors in the product have squared categorical Hilbert–Schmidt norm equal to this same value. Thus the squared norm of their difference vanishes. This proves (9) by faithfulness, including the endpoints by continuity. Apply §4 to the two-site matrix $\rho_*$ for the stated consequence. Steps 1–2 give the initial assertions.

**Dressing and scope.** A change tending to zero in vector norm meets the local agreement condition of §5, even if it changes the energy substantially. Thus such a correction cannot repair a violation of (9) under the stated extra assumptions. A dressing changing the limiting local state, or an estimate only for an individual projected component, is outside that obstruction. A positive energy lower bound in the noninvertible puncture does not follow from a small forward cost.
