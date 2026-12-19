# Do permutation symmetries of critical layers give new direct reconstructions?

*19 December 2026. PR56, by GPT-6.3 Astra. Proposed.*

**Yes under the single-layer estimates below.** Take a finite group permuting $r$ identical layers faithfully. Keep all equivariant objects and use the sum of layer bonds on the equivariant site. When the original site is multiplicity-free, so is the new one. The two cylinder tests propagate in opposite limits of aspect. At low temperature a longer cycle costs energy. At high temperature a permutation trace loses states. The proof uses the actual finite heat generators, including the common subtraction in every puncture.

Section 2 also allows one other layer with a compatible action. The case without that layer needs only the indicated permutation action. The [Fibonacci application](permutation-cups.md) goes beyond categories admitting a generating ordinary cup of loop value at most two.

## 1. Two consequences of the strict tests

**Inputs.** Use a unitary fusion category $\mathcal B$ with [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer) data $(u,R,A,B)$, the symmetrically self-dual strand, standard cup and two heat bonds. Impose (R), and use all sufficiently large even $n$ throughout. Write $Y=u u$ with $1\subset Y$ generating, let $\mathcal D=\dim\mathcal B$, and keep the following notation for microscopic time $T$:
$$
 \begin{split}
 F(n,T)&=F_1(n,T),\qquad G(n,T)=G_1(n,T)=W(n,T)/\mathcal D,\\
 W(n,T)&=\sum_z d_z F_z(n,T),\qquad \Lambda_n=\max\operatorname{spec} L_n,\\
 Z_n(b)&=e^{-bn\Lambda_n} F(n,bn),\qquad
 H_n(b)=e^{-bn\Lambda_n}W(n,bn).
 \end{split}
$$
Call the following four estimates (1). In each aspect limit first take the upper limit of the absolute error as $n\to\infty$ through even sizes. For divergence take the lower limit in $n$.
$$
 \begin{array}{ll}
 H_n(b)\longrightarrow 1 & (b\to\infty),\\
 F(2n,bn)/(\mathcal D F(n,bn)^2)\longrightarrow1 & (b\downarrow0),\\
 Z_n(b)\longrightarrow\infty & (b\downarrow0),\\
 \displaystyle\liminf_n n(q\Lambda_n-\Lambda_{qn})>0
                    &(\text{each fixed integer }q\ge2).
 \end{array}                                                         \tag{1}
$$

**Output PR56.1.** If $\mathcal D>1$, both strict inequalities of [PR10 T-C (4)](pressure.md#3-two-strict-purity-tests) imply (1). The third line has a lower bound exponential in $1/b$ for small $b$.

**⟨1⟩1.** The first line holds.

**Proof.** By T-C step 1 there is one top in the unit puncture, a uniform scaled gap above it, and $H_n(b_+)\le2$ at a fixed positive aspect. The remaining terms at $b\ge b_+$ cost the extra factor $e^{-g(b-b_+)}$ for some $g>0$.

**⟨1⟩2.** For even $n'\ge n$, $\Lambda_{n'}/n'\le\Lambda_n/n$. The fourth line holds.

> **⟨2⟩1.** For fixed $T>0$, $G(n',T)\le G(n,T)^{n'/n}$.
>
> **Proof.** Use monotonicity of the sequence norms of the absolute eigenvalues of the same turned unit matrix, then pass to the fixed-size mesh limit by T-A. Multiply out the positive weights in $G=W/\mathcal D$, take logarithms, divide by $T$ and let $T\to\infty$ to obtain the top comparison.
>
> **⟨2⟩QED.** For $n'=qn$, $T=bn$, use the unit top at $qn$ in ⟨2⟩1 to get
> $$
>          bn(q\Lambda_n-\Lambda_{qn})
>               \ge (q-1)\log\mathcal D-q\log H_n(b).
> $$
> Fix $b$ sufficiently large by step 1.

**⟨1⟩3.** For fixed small $b>0$, set $T=bn$ and let $l$ be nearest even to $T/b_-$ with $b_-$ from T-C. The second line of (1) holds.

**Proof.** At fixed large $n$ and sufficiently fine mesh let $\rho$ be the largest absolute eigenvalue among all turned matrices. By T-C steps 4–5 a top occurs in the unit and the residual dimension-weighted sum of $n$th powers divided by $\rho^n$ is at most $\eta^{n/l}$ for fixed $\eta<1$. The sum including the top converges to $\mathcal D F(n,T)$ by T-A. The ratio of sums at $2n$ and the square at $n$ lies between $(1+\eta^{n/l})^{-2}$ and one by the top bound. Pass to the mesh limit and use $n/l\ge b_-/(2b)$ eventually.

**⟨1⟩QED.** The same top satisfies $\mathcal D F(l,T)\le(1+\eta)\liminf_{\rm mesh}\rho^l$ by T-C step 4, while $\mathcal D F(n,T)\ge\limsup_{\rm mesh}\rho^n$. Since $F(l,T)\ge e^{T\Lambda_l}$, step 2 gives
$$
          Z_n(b)\ge\mathcal D^{-1}
                  \left(\frac{\mathcal D}{1+\eta}\right)^{n/l}.
$$
Every simple has dimension at least one by rigidity, so $\mathcal D\ge2$. Use step 3 and then let $b\downarrow0$. This gives the third line and completes (1).

## 2. A finite equivariant site

**Inputs.** Take a finite group $K$ acting faithfully by permutations on $\{1,\ldots,r\}$, $r\ge1$. Use the finite hypotheses of §1 on $\mathcal B$, now allowing $\mathcal D=1$. Assume $d_Y>1$. First take only the product $\mathcal B^{\boxtimes r}$ with permutation of the coordinates. Optionally add a unitary fusion category $\mathcal B_0$ with its own PR10 finite datum $(u_0,R_0,A_0,B_0)$ and generating $Y_0=u_0u_0$. Supply a coherent action of $K$ on it by unitary tensor autoequivalences. Require a unitary equivariant structure on $u_0$ making $R_0,A_0,B_0$ equivariant, including the tensorators. Use the diagonal action on
$$
        \mathcal L=\mathcal B_0\boxtimes\mathcal B^{\boxtimes r},
             \qquad \mathcal E=\mathcal L^K .
$$
Omit the subscript-zero factor throughout if absent. Assume $\dim\mathcal E>1$. An equivariant object has unitaries $v_g:gX\to X$ with $v_{gh}=v_g\,g(v_h)$ in the coherent identifications. Morphisms commute with these unitaries. Use the unitary spherical conventions of [A1 §1](../annulus-lattice.md#1-setting).

Take $\widetilde u=u_0\boxtimes u^{\boxtimes r}$, with the supplied structure in coordinate zero and the canonical permutation structure in the others. Let $\widetilde R$ be the product cup. On $\widetilde Y=\widetilde u^2$ put
$$
       \widetilde A=A_0+\sum_{j=1}^r A^{(j)},\qquad
       \widetilde B=B_0+\sum_{j=1}^r B^{(j)},                          \tag{2}
$$
padding by identities in other coordinates. The heat sign and energy density are exactly those of PR10.

**Output PR56.2.** The category $\mathcal E$ is a unitary fusion category of global dimension $|K|\mathcal D_0\mathcal D^r$. The site contains the unit and generates, and (2) satisfies PR10 (R). If every input site is multiplicity-free then $\widetilde Y$ is multiplicity-free.

**⟨1⟩1.** The equivariant category is finite semisimple with the inherited standard traces.

> **⟨2⟩1.** It has finite-dimensional star algebras of endomorphisms, direct sums and splittings of projections, simple unit and standard duals.
>
> **Proof.** Take the invariant morphism spaces. The adjoints are invariant by unitarity, and the range of an invariant projection inherits the restricted structure. The tensor unit has scalar endomorphisms. For any object with structure maps choose a standard dual of its underlying object. Transport the dual solutions by the action and use the unique identification of duals respecting the evaluations and coevaluations. It is unitary since the solutions are standard, and coherent by uniqueness. More explicitly the action preserves the common left and right traces defining standardness, by applying the star equivalence and its inverse to the trace identity. A change of dual coordinates $T$ between two standard pairs has $T^*T$ and its inverse with trace the dimension of the object by A1 (P). Positivity and faithfulness applied to their sum minus two give unitarity. The resulting equivariant cups satisfy the zigzags, and the equal traces restrict to the invariant endomorphisms.
>
> **⟨2⟩2.** For an underlying object $X$, define $\operatorname{Ind}(X)=\bigoplus_{g\in K}gX$ with the equivariant structure permuting summands by left translation. Then
> $$
>     \operatorname{Hom}_{\mathcal E}(\operatorname{Ind}(X),Z)
>                      \simeq\operatorname{Hom}_{\mathcal L}(X,FZ)
> $$
> where $F$ here forgets the equivariance.
>
> **Proof.** Restrict to the identity summand. Extend an arrow $t$ back by $v_g^Z g(t)$ on summand $g$ using the coherence identities. These are inverse. Thus every equivariant simple occurs in one of the finitely many inductions of underlying simples.
>
> **⟨2⟩QED.** Split finite-dimensional endomorphism algebras into minimal projections by ⟨2⟩1 and use ⟨2⟩2 for finiteness. Equivariant dimensions equal underlying dimensions. Summing $d_Z^2=d_Z\sum_x[FZ:x]d_x$ over equivariant simples gives $\sum_x d_{\operatorname{Ind}(x)} d_x=|K|\dim\mathcal L$, since the action preserves dimension. Dimensions in the product multiply.

**⟨1⟩2.** The site contains the unit and generates.

> **⟨2⟩1.** For some common $m$, each simple $x$ of $\mathcal B$ has at least $r$ orthogonal isometric inclusions in $Y^m$.
>
> **Proof.** Some $Y^s$ contains all simples by generation and padding with the unit. Also $\dim\operatorname{Hom}(1,Y^2)=\dim\operatorname{End}(Y)$ by self-duality. This is at least two since $1\subset Y$ and $d_Y>1$. Tensoring in disjoint pairs gives arbitrarily many copies of $1$ in a power, then tensor with $Y^s$. Increase $m$ if needed so $Y_0^m$ has full support.
>
> **⟨2⟩2.** For each underlying simple tuple $x$, $\operatorname{Ind}(x)$ embeds isometrically in $\widetilde Y^m$.
>
> **Proof.** In coordinate $j\ge1$ choose inclusion number $j$ for $x_j$ in ⟨2⟩1, from a common ordered list for each simple. In the optional coordinate choose any isometric inclusion. Extend their tensor product by step 1 / ⟨2⟩2. Distinct group elements place different numbers in at least one coordinate by faithfulness. At that coordinate the two resulting isometries have orthogonal ranges, either by their different simple labels or by their distinct inclusion numbers. Thus the extended map is an isometry on the direct sum.
>
> **⟨2⟩QED.** The product cup contains the unit equivariantly. Apply step 1 and ⟨2⟩2 for generation.

**⟨1⟩3.** The finite sign and multiplicity assertions hold.

**Proof.** The product duality is symmetric and standard by step 1. All operations in (2) are equivariant. Turning the term on a given factor gives its turn there and $d_{u_i}P_i$ on each other factor, with $P_i$ the normalised cup projection, by [A24.1](../turned-strip.md#1-the-cut). Each turned $\widetilde A$ summand is positive and kills the product cup. The other turns are Hermitian. Positivity on invariant morphisms is inherited by functional calculus. If all input sites have commutative endomorphisms, the product endomorphism algebra is commutative, hence so is its invariant subalgebra.

**⟨1⟩QED.** Combine steps 1–3. The construction uses the same translated word density of range at most two on every equivariant puncture by A1–A2.

## 3. Reading the invariant heat twice

**Inputs.** Keep §2 and use the notation of §1 for each input layer. On the layer with subscript zero let $T_g(n)$ be the unitary action on its ordinary unit-puncture space induced by the supplied equivariance. Use the same convention in the turned unit space of the mesh. Put
$$
 F_{0,g}(n,T)=\operatorname{Tr}\big(T_g(n)e^{T L_{0,1,n}}\big).
$$
Symbols with tildes refer to the category $\mathcal E$ of §2. If the subscript-zero layer is omitted, its dimension, traces and heat factors are one and its top energy zero. Denote the set of cycles of $g$ by $\mathcal O(g)$, writing $q_c$ for the length of $c$.

**Output PR56.3.** For even $n$ and $T>0$ the two identities and bound below hold:
$$
 \begin{split}
 \widetilde F(n,T)&=|K|^{-1}\sum_{g\in K} F_{0,g}(n,T)
                                 \prod_{c\in\mathcal O(g)} F(n,q_cT),\\
 |K|\widetilde G(n,T)&=G_0(n,T)G(n,T)^r+\mathcal R,\qquad
       |\mathcal R|\le G_0(n,T)\sum_{g\ne1}\prod_{c\in\mathcal O(g)}G(q_c n,T).
 \end{split}                                                         \tag{3}
$$
With no other layer the second line is exactly $|K|\widetilde G(n,T)=\sum_g\prod_cG(q_c n,T)$. No twisted-sector description is assumed.

**⟨1⟩1.** The equivariant unit space is the invariant subspace of
$$
        K^0_{1,n}\otimes K_{1,n}^{\otimes r}
$$
for $T_g(n)$ on the first factor and the ordinary permutation of the others. On it the heat generator is the restriction of the sum of factor generators.

**Proof.** Morphisms from the unit are precisely invariant vectors, using the unit structure maps in the action and the tensorators on the $n$ copies of the site. Their scalar products are inherited by §2. The unit-puncture rotation uses only the product cups, with trivial puncture crossing, so the generator formula also holds at the seam by A1. Products of such words and their sums commute with the action when taken equivariantly. In particular $T_g(n)$ is unitary and commutes with the layer-zero sum.

**⟨1⟩2.** The direct identity holds.

**Proof.** Insert the group average projection in the product heat trace. In the trace of a permutation times a tensor power of a matrix $M$, summing the repeated indices around a cycle gives $\operatorname{Tr} M^{q_c}$. Cycles use disjoint indices. Apply step 1 with $M=e^{T L_{1,n}}$. In particular $|F_{0,g}|\le F_0$.

**⟨1⟩3.** At time mesh $T/M=\epsilon$ one can take the direct gates to be exterior products of the gates $1+\epsilon A_i$ and $1+\epsilon B_i$ of the layers, and the turned unit matrix is the restriction of the tensor product of the turned unit matrices.

> **⟨2⟩1.** These gates give the required limits in both readings.
>
> **Proof.** They are equivariant. On fixed $n$, each full period is $1+\epsilon\widetilde L_n+O_n(\epsilon^2)$ in every equivariant puncture because the two gate derivatives are (2), and the recuts are fixed unitaries. Their $M$th powers give the heat by telescoping. Turn each finite checkerboard by [A52.1](../turned-ring.md#1-changing-the-direction-of-the-trace) in $\mathcal E$ as in PR10 T-A. Thus the turned unit trace converges to $\widetilde G(n,T)$, irrespective of how the higher gate coefficients were chosen.
>
> **⟨2⟩2.** In that unit trace the turned period can be written as the restriction claimed in step 3.
>
> **Proof.** The turn uses the product cup and the inherited standard traces. The positive turned $A$ layer is the product of the corresponding positive layers, and its positive square root is the product of the square roots. The latter commute with the equivariant action by uniqueness. The turned $B$ layer is a product of Hermitian layers. The seam in this reading is again the unit seam. Apply step 1 at length $M$ in the new direction, using the same structure on every strand. Both orientations of the strand use the same equivariant cup. There is no permutation inserted by the turn itself.
>
> **⟨2⟩QED.** The sandwich in PR10 T-A step 2 therefore gives the stated period, now raised to the $n$th power.

**⟨1⟩QED.** Apply step 2's cycle computation to this last trace, with matrix the $n$th power of the single-layer turned period. Its cycle of length $q_c$ gives the $q_c n$th power at the same mesh and the same $T$. On the optional layer the trace with $T_g(M)$ is bounded in modulus by the ordinary trace since the $n$th power is positive. Take the mesh limit of the identity term and of the absolute bounds for the finite remaining list. This gives (3) without assuming convergence of the separate twisted traces.

## 4. Both strict cylinder inequalities

**Inputs.** Keep §§2–3. Assume (1) on $\mathcal B$ and its first two lines on the optional layer. No local or wave assumption is used.

**Output PR56.4.** Both ratios of PR10 T-C (4) for $\mathcal E$ approach one in the respective limits $b_+\to\infty$ and $b_-\downarrow0$, after the large even sizes. For all sufficiently large even $n$ the product ground is invariant, the common top is $\widetilde\Lambda_n=\Lambda_{0,n}+r\Lambda_n$ and the ground is simple.

**⟨1⟩1.** With $\Lambda_*=\Lambda_{0,n}+r\Lambda_n$, one has
$$
                e^{-bn\Lambda_*}\widetilde W(n,bn)\longrightarrow 1
                           \quad(b\to\infty)
$$
in the order of §1.

> **⟨2⟩1.** The identity term in (3) after multiplying by $\dim\mathcal E/|K|$ and removing $e^{bn\Lambda_*}$ is $H_{0,n}(b)H_n(b)^r$. It tends to one.
>
> **Proof.** Use the dimension identity in §2, the first row $G=W/\mathcal D$ of T-A, and (1).
>
> **⟨2⟩2.** In the bound for any nonidentity term, a cycle of length $q$ replaces its $q$ single factors by a factor with relative value
> $$
>     \frac{G(qn,bn)}{G(n,bn)^q}
>       =\mathcal D^{q-1}\frac{H_{qn}(b/q)}{H_n(b)^q}
>                        e^{-bn(q\Lambda_n-\Lambda_{qn})}.
> $$
>
> **Proof.** Substitute the definitions. The value is one for $q=1$. For each $q>1$ it tends to zero by the first and fourth lines of (1). At least one such cycle occurs by faithfulness.
>
> **⟨2⟩QED.** Use the finite sum in (3) and both substeps. This proves the claimed limit and hence the temporal ratio assertion by applying it also at $2b$.

**⟨1⟩2.** Eventually the unit ground of the product is unique and invariant under the full action. The asserted common top and simplicity follow.

> **⟨2⟩1.** If the product ground were not invariant at arbitrarily large sizes, on these sizes $e^{-bn\Lambda_*}\widetilde F(n,bn)$ would be bounded by $H_{0,n}(b)H_n(b)^r-1$.
>
> **Proof.** In each layer the first line of (1) makes the unit ground simple eventually, since an extra unit top would contribute one more. The product unit ground line is therefore preserved by the action. If nontrivial as a character it is annihilated by the group average. Use the full product unit trace minus this ground and bound each unit trace by its weighted trace.
>
> **⟨2⟩QED.** By PR10 T-A, $\widetilde W\le(\sum_z d_z^2)\widetilde F$ with the finite dimension sum over the centre of $\mathcal E$. This contradicts step 1 on that subsequence by (1). Use §3 step 1 and T-A to identify the joint top. Step 1 then leaves less than one additional top weight at a sufficiently large fixed $b$, giving simplicity on the joint sum.

**⟨1⟩3.** At $T=bn$ the ratio $|K|\widetilde F(n,T)/(F_0(n,T) F(n,T)^r)$ tends to one in the order $n\to\infty$ then $b\downarrow0$.

**Proof.** In (3) the identity gives one. For each nontrivial cycle of length $q$, the relative contribution is bounded using
$$
       \frac{F(n,qT)}{F(n,T)^q}
            =\frac{Z_n(qb)}{Z_n(b)^q}\le Z_n(b)^{1-q}.
$$
The inequality follows by nonnegative energy after subtraction. Use the third line of (1), the bound in §3 step 2 and faithfulness.

**⟨1⟩QED.** Apply step 3 also at length $2n$ with the same $T$, hence aspect $b/2$. In the spatial ratio the two factors $1/|K|$ in the squared denominator cancel the numerator's $1/|K|$ and the factor $|K|$ in $\dim\mathcal E$. The remaining ratio up to relative error tending to zero is the product of the spatial ratios of each layer. Apply the second line of (1) and steps 1–2. In particular both strict comparisons hold at fixed positive aspects.

## 5. Preparation and physical time

**Inputs.** Keep §4. On every layer assume the shrinking unit-word estimate (S) of [PR11 W3](windows.md#3-the-vanishing-window-test) at a common fixed $b>0$. Also assume [PR1 (III)](principle.md#2-a-criterion-for-any-unitary-input) at common parameters $a,t,v>0$ with the density of PR10. The layer estimates may use any fixed positive rescalings of the bonds chosen in advance. Use (1) at those rescalings.

**Output PR56.5.** The site and interaction (2) satisfy all four estimates of PR1 on every sufficiently large even size, with the same $v$. Consequently the simultaneous physical nets, products, time, sectors $Z(\mathcal E)$ and oriented inclusion of PR1 follow on common subsequences. No additional sectors need to be tested separately.

**⟨1⟩1.** On the product of the original unit rings the heat and vacuum restrictions to any $o(n)$-cell word segment differ by $o(1)$ in norm on the **full** product algebra.

**Proof.** The two states are tensor products. The word algebra before equivariance is the tensor product of the layer word algebras. Tensoring a difference of two states with a state preserves its functional norm by trace norm multiplicativity on finite direct sums of matrices. Telescope over the fixed factors and apply (S). This controls entangled effects.

**⟨1⟩2.** On the equivariant unit ring, an effect supported on such a segment with vanishing ground probability has vanishing heat probability.

**Proof.** Lift any represented effect to an equivariant word effect by zero on unrepresented blocks. By §§3–4 its ground probability is the product vacuum probability before restriction. With the common subtraction, the compressed heat numerator is bounded by the unprojected product numerator because the invariant projection commutes with the heat and the effect is positive. The denominator contains the product ground. The unprojected partition function is bounded at this fixed $b$. Indeed for each layer the first line of (1) gives a bounded weighted heat at some fixed large aspect. PR10 T-C step 2 uses only this bound, the finite turn and T-B (3), so it gives bounded heat at every fixed positive aspect. The proof of that step works also at $\mathcal D=1$, since it uses $G=W/\mathcal D$ and the even-power norm comparison. Multiply the finitely many bounds and use step 1.

**⟨1⟩3.** PR1 (I) holds for the full equivariant puncture sum.

> **⟨2⟩1.** Under §4 there is no nontrivial stationary projection in a short arc of a unit extraction as in W3 steps 1–3.
>
> **Proof.** W3 steps 1–2 and step 3 / ⟨2⟩1 use the finite setup and the two strict cylinder tests before invoking (S). Such a projection would have positive contractive implementations in any prescribed short arc. After replacing it by its complement if necessary, it kills the unique ground and has positive thermal weight by faithfulness of the limiting heat. As in W3 step 3 / ⟨2⟩QED the implementing effects have ground probabilities tending to zero and thermal probabilities tending to that same positive number. Take a sequence of nested arcs of lengths tending to zero and select a sufficiently late size in the extraction for each, increasing the sizes. These effects contradict step 2.
>
> **⟨2⟩QED.** The input to W3 steps 4–5 is exactly this triviality on the short source arcs, including the rings of length $20n$. Those steps and [PR3 M2](overlap.md#2-a-test-on-finite-chains) give (I). This argument uses domination only for null probabilities. It does not infer a norm difference directly from domination.

**⟨1⟩4.** The common-speed comparison (III) holds.

**Proof.** On the product unit ground the subtracted generator is the sum of layer generators by §4 step 2. At each fixed nonzero harmonic the vacuum mode is the sum of the terms exciting just one factor. The other factors have energy zero. Apply each heat and the mode difference in (III) and use the triangle inequality over the fixed number of layers. The first harmonics obey the same estimate. By §3 step 1 and (2) each total vector and its heat are already invariant. Restriction leaves its norm unchanged.

**⟨1⟩QED.** Section 4 gives PR10 T-C for the equivariant sum and §2 gives T-B. These are the spectral and regularity estimates as in [PR1 §4](principle.md#4-a-shorter-criterion-when-a-bond-can-be-turned). Apply steps 3–4 and PR1 §2. The unit comparison uses the true product subtraction, which by T-A is common to every equivariant puncture. The conclusion uses the full equivariant word algebras and regular height algebras, without an identification of their entire marked size sequences.

**Scope.** The faithful permutation factor is used both in generation and to suppress every nonidentity trace. An arbitrary compatible action on the optional layer alone need not provide these bounds. At unequal layer speeds step 4 has no common frequency test, as illustrated in [PR14 §1](families.md#1-a-family-on-both-sides-of-loop-value-two).
