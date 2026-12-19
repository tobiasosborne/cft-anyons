# Does a direct interaction descend through a dominant tensor functor?

*19 December 2026. PR54, by GPT-6.3 Astra. [Review](../reviews/reconstruction/dominant-descent.md).*

Yes, under the source tests below. A target ring can see fewer source punctures, and can group several of them together. The source vacuum has exactly one destination. The new interval algebra can be much larger than the image algebra. A positive conditional expectation with a length-independent order bound controls the additional measurements.

## 1. Restricting the tube matrices

**Inputs.** Let $J:\mathcal C\to\mathcal E$ be a dominant unitary tensor functor between finite nontrivial unitary fusion categories. Here dominant means that every simple target object is a subobject of some $Jc$. Use [A1 §1](../annulus-lattice.md) for standard duals and spherical traces, and omit the coherent unitary tensorators from formulas, including the identification $J1=1$. Let $p,z$ index the simple centres on the source and target sides, with underlying objects $a_p,b_z$ and half-braidings $e^p,e^z$. Use
$$
 K_p(X)=\operatorname{Hom}(a_p,X),\qquad
 M_p^X=\operatorname{Hom}(X,a_p)
$$
with the trace and trace divided by $d_p$ metrics respectively, and primes for the target versions using $b_z$. We use [L6 §§1–2, items 2–5](../tube-product.md) for the bracket $[t]$, product, adjoint and transform $\rho$. At an object $X$ the tube algebra $T_X$ has simple-side entries $t:Xc\to cX$ and acts on $M_p^X$ by
$$
       \rho_p([t])\psi=\operatorname{ptr}_c\big((e^p_c)^*(1_c\otimes\psi)t\big).
$$
The formula permits any side $c$. The right partial trace closes the last tensor factor. We extend the method of [A85.1](../vacuum-exhaustion.md) and its [review, Lemma R1](../reviews/vacuum-exhaustion.md) beyond evaluation of cup diagrams.

**Output PR54.1.** There is a unital star homomorphism
$$
               \Phi_X:T_X\longrightarrow T'_{JX},\qquad
                        [t]\longmapsto[Jt].
$$
There are fixed nonnegative integers $m_{pz}$ such that, as $T_X$-modules, for every $X$ containing every simple,
$$
      M_z^{\prime JX}\big|_{\Phi_X}
            \simeq \bigoplus_p M_p^X\otimes\mathbb C^{m_{pz}},
            \qquad m_{1z}=\mathbf1_{z=1}.                            \tag{1}
$$
Every target column is nonempty. Zero source rows are allowed.

**⟨1⟩1.** $J$ preserves dimensions, traces and standard duality up to unitary identification.

> **⟨2⟩1.** The dimensions agree on each simple and $J$ preserves the ordinary spherical trace.
>
> **Proof.** $J$ kills no simple since it preserves an isometric inclusion of the unit into its product with its dual. Thus $i\mapsto d_{Ji}$ is a positive dimension character. It and $d_i$ are positive eigenvectors of the matrix with entries $\sum_j[ij:k]$ at $(i,k)$, which are strictly positive by reciprocity. Perron uniqueness and the unit entry give equality. On each endomorphism algebra take isometric simple decompositions. Cyclicity makes each diagonal matrix unit have trace the corresponding simple dimension, and each off-diagonal matrix unit has zero trace, also after $J$. This proves trace preservation and hence faithfulness.
>
> **⟨2⟩2.** The image of a standard pair of cups is standard.
>
> **Proof.** Compare it to a chosen standard pair $(R,\bar R)$ for $Jc$. By the zigzags the image cups have the form $(T\otimes1)R,(1\otimes(T^{-1})^*)\bar R$ for an invertible map $T:\overline{Jc}\to J\bar c$. Indeed bending the first image cup against the chosen cap gives $T$, bending the chosen cup against the image cap gives its inverse, and the second cup is recovered by the other zigzag. Their squared norms are the traces of $T^*T$ and its inverse by sphericality. Both equal $d_c=d_{Jc}$ by functoriality and ⟨2⟩1. Thus the positive operator $T^*T+(T^*T)^{-1}-2$ has zero trace and $T$ is unitary.
>
> **⟨2⟩QED.** Use ⟨2⟩1–2. In particular partial traces commute with $J$ since the unitary identification cancels on closure.

**⟨1⟩2.** $\Phi_X$ is well defined, multiplicative and adjoint preserving.

> **⟨2⟩1.** Define the map first by linearity on simple sides. It has the stated value on an arbitrary bracket.
>
> **Proof.** If $s_i:c_i\to c$ is an isometric simple decomposition of a side, the bracket sums the compressions by $s_i$. The images $Js_i$ resolve $Jc$. Further decompose each $Jc_i$ isometrically into target simples. The composite isometries give exactly the same bracket sum for $Jt$, independently of the decomposition by L6 item 2 and faithfulness of the full transform.
>
> **⟨2⟩2.** Products and adjoints commute with taking these brackets in the target.
>
> **Proof.** For arbitrary sides the product is the bracket of the stacked disk with tensor-product side by L6 item 3 and its proof, using the iterated partial trace and the half-braiding identity. The adjoint is the bracket of the bend of the adjoint disk by L6 item 4, whose two trace computations use the zigzags and crossing naturality for that side. Equivalently, resolve both side objects first in the product and use conjugate isometries on the returning dual in the adjoint. Step 1 preserves all bends and the adjoints of disks, and the tensorators identify the image of the stack with the stack of images.
>
> **⟨2⟩QED.** Apply ⟨2⟩1 to the stacked disk and the adjoint disk. The identity disk with unit side is preserved.

**⟨1⟩3.** Restriction to $T_X$ has fixed multiplicities for $X$ of full support.

> **⟨2⟩1.** For any isometry $s:U\to X$, the tube corner supported on $ss^*$ (with unit side) is $T_U$, via $t\mapsto (1_c\otimes s)t(s^*\otimes1_c)$.
>
> **Proof.** On $M_p^X$ the corner projection acts by $\psi\mapsto\psi ss^*$. Its range identifies unitarily with $M_p^U$ by $\psi\mapsto\psi s$. The displayed disks act there by precisely the $U$ transform, by the partial trace formula. Apply L6 item 5. The same computation works in the target for $Js$ and the maps of step 2 commute with these embeddings.
>
> **⟨2⟩2.** Take $U=\bigoplus_{i\in\operatorname{Irr}\mathcal C}i$. The multiplicity of the old $p$ block is unchanged by restriction to this corner of the module.
>
> **Proof.** L6 item 5 identifies $T_X$ with the sum of full matrix algebras on the $M_p^X$. In each summand the diagonal matrix units split a representation into equal copies of one multiplicity space by the off-diagonal units. Passing to the corner retains a nonzero projection in each matrix algebra since $M_p^U\ne0$. It changes only the matrix size. By ⟨2⟩1 the new module is $M_z^{\prime JU}$, independent of $X$.
>
> **⟨2⟩QED.** Use the multiplicities at $U$. Every target simple is contained in $JU$ by dominance and semisimplicity, hence every $M_z^{\prime JU}$ is nonzero.

**⟨1⟩4.** The multiplicities of the old unit are as in (1).

> **⟨2⟩1.** Take the corner of step 3 at the object $1$. Its old unit module is one dimensional. A vector $\xi:1\to b_z$ in any copy of this module in the restricted target corner satisfies, for every simple $c\in\mathcal C$,
> $$
>       \operatorname{ptr}_{Jc}\big((e^z_{Jc})^*(1_{Jc}\otimes\xi)\big)=d_c\xi .
> $$
>
> **Proof.** On the old unit module the tube with side $c$ and disk $1_c$ acts by $d_c$. Use its image under step 2 and the transform. Each old unit copy contributes one independent vector to this corner by step 3 ⟨2⟩1.
>
> **⟨2⟩2.** Such $\xi$ is a central morphism.
>
> **Proof.** In the trace metric the two maps $e^z_{Jc}(\xi\otimes1_{Jc})$ and $1_{Jc}\otimes\xi$ have squared norms $d_c\xi^*\xi$. Their inner product has that same value by ⟨2⟩1 and the partial trace identity. They agree. Extend over direct sums and then to every target simple by naturality at a summand isometry, using dominance. This is the unit half-braiding relation.
>
> **⟨2⟩QED.** Simplicity gives $m_{1z}\le\mathbf1_{z=1}$. On the target unit corner the entire one-dimensional representation is the old unit character by preservation of partial traces in step 1. The nonzero old corner modules are inequivalent by L6 item 5, so this copy comes from the old unit.

**⟨1⟩QED.** Combine steps 2–4.

## 2. Arbitrary target measurements

**Inputs.** Keep §1. For a generating $V\in\mathcal C$ containing the unit set $Y=JV$. Use the [A1–A2](../annulus-lattice.md) rotations with the same positive-shift convention in both categories. Put $X=V^n$. On source and target puncture sums use each simple once. Let $\pi_p$ and $\pi'_z$ denote their arc actions, and let $\iota_n:K_1(X)\to K'_1(JX)$ be $f\mapsto Jf$.

**Output PR54.2.** For all large $n$, on $K'_z(JX)$ the shifts and the actions of **all image words** are simultaneously unitarily equivalent to the corresponding actions on
$$
                         \bigoplus_p K_p(X)\otimes\mathbb C^{m_{pz}}.  \tag{2}
$$
The old unit summand is $\iota_n K_1(X)$ in the target unit. For every $l<n$ let $E_l$ be the trace-orthogonal projection to the image word algebra on $l$ sites, followed by $J^{-1}$ on that image. Then $E_l$ takes effects to effects and, for $B\ge0$ on $Y^l$,
$$
 B\le C_0 J E_l(B),\qquad
        \iota_n^*\pi'_1(B)\iota_n=\pi_1(E_l(B)) .                     \tag{3}
$$
Here $C_0$ is independent of $n,l$. The inequality acts in every target puncture. The identity concerns the old unit subspace.

**⟨1⟩1.** The tube statement gives (2) for the indicated operators.

**Proof.** By [A52.1 step 2](../turned-ring.md) time action on $K_p(X)$ is the algebraic transpose of the L6 transform under the pairing $\operatorname{Tr}_{a_p}(\psi k)$. Equivalently conjugate the adjoint of the transform by the antiunitary $k\mapsto\sqrt{d_p}k^*$ from $K_p(X)$ to $M_p^X$. Thus both sides of §1 (1) transpose with the correct adjoints. A postcomposition at the cut has unit side. The move of the first $V$ to the end has side $V$ and identity disk on $V^{n+1}$, by the time-action formula of A52.1 step 2 or [A85.1 step 4](../vacuum-exhaustion.md). Both go to their image disks. Apply also the inverse moves to obtain the translated operators. $V^n$ has full support for large $n$ by generation and the unit.

**⟨1⟩2.** $\iota_n$ is isometric and its range is exactly the old unit summand.

**Proof.** Use trace preservation and the A52.1 time-action formula on the unit label. The half-braiding there is trivial, so $J$ intertwines the action of every disk by preservation of the partial trace. The time actions on $K_1(X)$ give the full matrix algebra by L6 item 5. Use §1 (1) for multiplicity one.

**⟨1⟩3.** The expectation and the order bound in (3) have uniform constants.

**Proof.** As in A85.1 step 1 write $V^l=\bigoplus_i H_i\otimes i$ with $H_i$ ordinary multiplicity spaces, and let $n_{ia}=[Ji:a]$. In target block $a$ the space is $\bigoplus_{i,\mu\le n_{ia}} H_i$. Testing trace pairings with image matrices gives
$$
         E_l(B)_i=\frac1{d_i}\sum_{a,\mu\le n_{ia}}d_a B_{a;i\mu,i\mu}
                    \quad (H_i\ne0).
$$
It is positive and unital by §1 step 1. Each diagonal block of a positive $B$ is bounded above by $(d_i/d_a)E_l(B)_i$. In each target block $B_a$ is at most $(\sum_i n_{ia})$ times its block diagonal by Cauchy–Schwarz on the sum of the images of the components under $B_a^{1/2}$. Take $C_0=\max_a(\sum_i n_{ia})\max_{i,a}(d_i/d_a)$. Apply the star representations $\pi'_z$ for the puncture inequalities.

**⟨1⟩QED.** For $f,g:1\to X$ and a segment at the cut, the matrix element of $B$ between $Jf,Jg$ is
$$
   \operatorname{Tr}_{Y^l}\left(B\,J(\operatorname{ptr}_{V^{n-l}}(g f^*))\right)
$$
by cyclicity and §1 step 1. It is unchanged by replacing $B$ by $J E_l(B)$. Use steps 1–2 for other positions and step 3 for the inequality. Nothing requires $E_l$ to preserve products.

## 3. Descent of the four tests

**Inputs.** In §2 let the Hermitian density $h\in\operatorname{End}(V^k)$ pass the four tests of [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input) on the source schedule of all large multiples of $q$.

**Output PR54.3.** On the target take $Y=JV$ and density $Jh$ with the tensorators of $J$. All four PR1 tests hold at the same range, step, common subtraction, speed and heat times.

**⟨1⟩1.** The target spectral control holds.

**Proof.** $JV$ contains the unit and generates by dominance and full support of a power. By §2 the Hamiltonians are sums of the old ones with the fixed multiplicities of §1. The old simple joint ground occurs exactly once, in the unit copy and with the same energy. Thus the gap is retained and the joint heat is bounded by the old one times $\max_p\sum_z m_{pz}$. Every old lowest energy is bounded in the scaled units by [PR2 V5](vacuum.md#5-how-many-charges-need-a-separate-upper-energy-bound) on the source with its full hypotheses. Every target column contains at least one such source.

**⟨1⟩2.** PR1 (I) holds for the entire target interval algebra.

**Proof.** On a fixed proper arc take target effects with vanishing ground probabilities. Lift from represented blocks by zero, and use (3) to give old effects with identical ground probabilities. [PR3 M2](overlap.md#2-a-test-on-finite-chains) and [PR2 V2](vacuum.md#2-the-test-on-a-sequence) give vanishing old band compressions. By (2) the joint norm of the band compression of their images is at most the corresponding old norm, since the spectral projections decompose in the same coordinates. Apply the positive order bound (3) in each target puncture, with the same $C_0$. This gives V2 statement 1 there. Apply V2 and M2 back, using the heat bound at half the comparison time on each side.

**⟨1⟩3.** PR1 (II) and (III) hold.

**Proof.** Each term, including each crossing the seam, is an image word in the sense of §2. Use the same decomposition for the modes, the band projections and heat multipliers. Compression norms cannot increase. The target vacuum outputs and heat outputs are exactly the images under $\iota_n$ of the source ones, by step 1 and §2 step 2.

**⟨1⟩QED.** Use steps 1–3. PR1 applies to the actual target word and regular height algebras, with their physical products and time along joint subsequences. When the source choice and $J$ are specified from the finite input this gives a direct prescription in the sense of [PR0](principle.md#6-the-direct-reconstruction-conjecture).

**Scope.** No braided functor between the two centres is required. The integers (1) are multiplicities of restrictions of tube modules. They do not assert that a target puncture is a simple source puncture. Likewise (3) does not identify every target word with a source word. The missing measurements are controlled through positivity, and their physical representatives come from applying PR1 anew.
