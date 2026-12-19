# Which Tambara–Yamagami categories admit a direct critical chain?

*19 December 2026. PR86, by GPT-6.3 Astra. [Review](../reviews/reconstruction/ty-transfer.md).*

**Results.** Use a finite abelian group $A$, a nondegenerate symmetric bicharacter $\chi$ and either sign. Denote the unitary Tambara–Yamagami category by $\mathcal T(A,\chi,\nu)$, $\nu=\pm1$.

- For $A=(\mathbb Z/2)^a\times(\mathbb Z/3)^b$, $a+b>0$, the multiplicity-free site consisting of all simples once passes [PR1](principle.md#2-a-criterion-for-any-unitary-input) with the fixed range-four interaction of §2. Both ray charges are $1+a/2+4b/5$. The odd strand dimension $\sqrt{|A|}$ is unbounded.
- For any isotropic $K\le A$, critical selection on $\mathcal T(K^\perp/K)$ suffices for $\mathcal T(A)$ at the same sign. The quotient uses the induced bicharacter. This separate transfer in §§3–4 allows multiplicities. In particular it works for **every** abelian group of order $2^r3^s$, and for cyclic groups of order $u^2 q$ with $q=1,2,3,6$, including when $u$ shares primes with $q$.

The small-prime input in §2 consists of signed Ising spins and, when $b>0$, the three-state ordinary cup chain with the stated external inputs. We need no estimate on an ordinary cup chain of loop value $\sqrt{|A|}$ for large $A$.

## 1. Conventions and products

Use additive notation. The even part is $\mathrm{Vec}_A$ with trivial associator, the odd simple is $x$, and $g x=xg=x$, $x^2=\bigoplus_{g\in A}g$. Write $d=\sqrt{|A|}$. In orthonormal splitting coordinates take the usual skeletal data of [Marín-Salvador, §2.1, p. 7](https://arxiv.org/pdf/2503.14596#page=7). The nontrivial scalar associators are $\chi(g,h)$ at $(g,x,h)$ and $\chi(g,s)$ on output $s$ at $(x,g,x)$. The triple $x,x,x$ uses the unitary matrix
$$
                          \frac{\nu}{d}\overline{\chi(g,h)}
$$
from first-pair channel $g$ to last-pair channel $h$. Other identifications are identities on matching labels, including the forced translations of the channels at $(g,x,x),(x,x,g)$. At $|A|=1$ the same formulas mean a pointed category of order two. The input may be supplied in these coordinates or by a unitary tensor equivalence to them. To transport a word through an equivalence use [PR54 §§2–3](dominant-descent.md).

Call an interaction *passing* when it satisfies all four PR1 tests on sufficiently large multiples of a fixed integer. We record the product rule used below.

**Inputs.** Take finitely many nontrivial unitary fusion categories with passing sites and densities of speeds $v_i$. Choose $v>0$ and multiply density $i$ by $v/v_i$.

**Output PR86.1.** On the exterior product site, the sum of those densities with identity on the other coordinates, padded to the largest range, passes at speed $v$ on the common schedule of multiples. The unit energies add after scaling by the rates. The ray charges add on simultaneous extractions.

**⟨1⟩1.** The punctures, rings and full local word algebras factor by coordinates.

**Proof.** The argument of [PR14 F-A step 1](families.md#1-a-family-on-both-sides-of-loop-value-two) works for arbitrary factors. Testing one coordinate at a time gives the central Hom spaces for the product objects as the tensor products of those for each factor. The resulting central simple tuples exhaust by the centre dimension identity used there. [A1](../annulus-lattice.md) gives tensor product shifts, and Hom spaces and postcomposition factor. Finite tensors of local matrices span the full tensor product matrix algebra, including entangled effects. With the unit in every site, one common power contains every simple tuple.

**⟨1⟩2.** Spectral control and preparation hold.

**Proof.** The joint scaled energies are sums of commuting positive terms on the corresponding factors. The product heat trace, minimum scaled gap and tensor generators placed in single coordinates give test 1. By [PR2 V2](vacuum.md#2-the-test-on-a-sequence) and [PR3 M2](overlap.md#2-a-test-on-finite-chains), (I) holds at each fixed positive inverse temperature in each factor by the uniform heat bounds. After restriction the product heat and ground densities factor by step 1, so the trace in (I) is the product of those traces for the individual temperatures. Each lies in $[0,1]$ by trace Hölder. The iterated limit is one.

**⟨1⟩3.** Tests (II) and (III) hold.

**Proof.** Enlarge the joint band to the product of the rescaled individual bands for (II). In (III) the individual comparison holds for all positive times. Indeed on a fixed band the quotient of the new and old difference multipliers extends continuously at the common zero, and damping gives uniform tails by (II) on successive unit energy slices. For the first harmonics use the ratio of the two dampings on each fixed band. The physical speed now agrees in every coordinate. Each vacuum mode is the sum of the individual outputs with the other factors in their ground, so the triangle inequality gives (III).

**⟨1⟩QED.** The summands at a fixed nonzero harmonic are eventually orthogonal also after heat, since each mode has zero ground expectation by translation. Apply PR1 §3 (7), with the rate cancelled by the common speed in the normalised mode.

## 2. A homogeneous bond at arbitrary strand dimension

**Inputs.** Let $A=(\mathbb Z/2)^a\times(\mathbb Z/3)^b$ as above. Write $q_i=2,3$ for the orders of the coordinate groups. Choose coordinates from step 1 below. On $x^2$ take the diagonal heat bond
$$
       T(g)=\sum_i t_{q_i}(g_i),\qquad
       t_2(j)=(-1)^j,\qquad
       t_3(j)=\frac43\left(\sqrt3\,1_{j=0}-\frac1{\sqrt3}\right).     \tag{1}
$$
Use [PR52 §§1–3](group-transport.md) with [PR65 §3](free-preparation.md#3-passing-to-signed-permutations-and-the-word-chains) for the binary coordinates. For the ternary coordinates use the ordinary paired cup inputs of [PR80.5](graded-transfer.md#5-full-categories-at-small-strand-dimension), including the [R63 scope correction](../reviews/uniform-conformal.md) and [rate transfer](../reviews/diagram-rate.md) at $d_3=\sqrt3$. This includes the A49 crossing input at cluster weight three, R47.1, R61.1 and A60.2 on the paired and diagram chains.

**Output PR86.2.** Use $Y=x\oplus x^2$, (1) and the [PR80 §1](graded-transfer.md#1-the-fixed-interaction-and-subtraction) interaction with $\lambda=3/4$ and the bulk $f$ of that section. It passes in $\mathcal T(A,\chi,\nu)$ on all sufficiently large multiples of eight, with speed $4\pi$ and both charges $1+a/2+4b/5$.

**⟨1⟩1.** There are coordinates for which
$$
            \chi(g,h)=\prod_i \exp(2\pi i u_i g_i h_{\pi(i)}/q_i).
$$
Here $u_i=1$ on binary coordinates, $u_i=\pm1$ on ternary coordinates, and $\pi$ is a product of disjoint transpositions of binary coordinates.

**Proof.** Different primary components are orthogonal since the order of the pairing divides both orders. Choose the indicated roots of unity to write the two forms as symmetric bilinear forms over their prime fields. Split off a vector of nonzero self-pairing with its orthogonal complement as long as possible. On a nonzero remaining space in characteristic three polarization would contradict nondegeneracy. In characteristic two take a vector and a partner with pairing one, split off their nondegenerate alternating plane, and iterate. This gives the asserted bases.

**⟨1⟩2.** The centred turn condition of [PR81 §1](graded-controls.md#1-paired-input-and-two-vacuum-lines) holds, using §6 there if $\nu=-1$. In paired coordinates the interior bond is (1) and the bond between adjacent paired cells has matrix
$$
       |g,h\rangle\ \longmapsto            \sum_{r\in A} c(r)|g+r,h-r\rangle,
       \qquad c(r)=\frac1{|A|}\sum_{y\in A} T(y)\chi(r,y) .           \tag{2}
$$

> **⟨2⟩1.** A standard cup is $R=\sqrt d\,i_0$ where $i_0$ includes the unit in $x^2$. The opposite cup is $\nu R$. On four strands the middle bond has (2).
>
> **Proof.** The zigzag coefficient uses the $0,0$ entry of the triple matrix multiplied by $d$, giving $\nu$ before the opposite sign. On output $g+h$ reassociate the two pairs to the left. The associator with the first pair fused to $g$ just matches the output labels. Changing the first three strands to the middle channel $y$ therefore uses the triple matrix of §1 on $g$. Apply $T(y)$ and invert the matrix. The two signs cancel and the output $g+r$ of the first pair has coefficient $c(r)$. The final pair must be $h-r$.
>
> **⟨2⟩2.** $c(0)=0$ and the only nonzero values are at $r$ supported on one coordinate, equal to $1$ for a binary coordinate and $4/(3\sqrt3)$ for a ternary coordinate.
>
> **Proof.** Each term of (1) has mean zero on its coordinate. Summation over the other coordinates forces their dual entries to vanish. The sole remaining nontrivial character sum divided by the coordinate order gives the stated values. The permutation and signs of step 1 preserve this list.
>
> **⟨2⟩QED.** In symmetric coordinates the [A24 §1](../turned-strip.md#1-the-cut) turn reads the matrix element of the middle bond from $|0,g\rangle$ to $|g,0\rangle$ times $d$ from the cups. Hence $S(T)$ is diagonal with entries $d c(g)$, positive and zero on $R$. Two turns transpose the channels $g\mapsto-g$, fixing $T$. For the other sign, PR81 §6 changes only the sign of the triple-odd matrix. Both the computed middle bond and the even data stay the same.

**⟨1⟩3.** The paired word chain in $\mathrm{Vec}_A$ is precisely a product of passing chains, with speed $4\pi$ in each coordinate.

> **⟨2⟩1.** The binary factor is one Ising spin with its flip action.
>
> **Proof.** Identify $\mathrm{Vec}_{\mathbb Z/2}$ unitarily with $\operatorname{Rep}(\mathbb Z/2)$ by sending each grade to the corresponding character, with the canonical tensor products. In the spin basis $|+\rangle,|-\rangle$ use $(|+\rangle+(-1)^g|-\rangle)/\sqrt2$ for the grade vectors. The internal bond is the bit flip $X$ and the middle bond flips both grades by (2), hence is $Z\otimes Z$. The paired density is precisely (1) of PR52 for this faithful action. Its tests and charge $1/2$ follow by PR52.1–3 using PR65.3 for preparation. The equivalence preserves the full measurements by its tensorator and A1. This argument needs no crossing estimate at cluster weight two.
>
> **⟨2⟩2.** Each ternary factor has the paired cup density at rate $4/3$.
>
> **Proof.** In a single $\mathcal T(\mathbb Z/3)$ the centred ordinary cup bond is $\sqrt3\,1_{g=0}-1/\sqrt3$. By (2) its middle bond translates the adjacent grades in opposite directions by either nonzero element with coefficient $1/\sqrt3$. These are exactly the contributions in (1)–(2) after multiplying by $4/3$. Use PR80.5 step 2 on its paired category, where $\gamma=\pi/6$, $v_0=3\pi$ and the charge is $4/5$. The rate therefore gives $4\pi$.
>
> **⟨2⟩QED.** The site $x^2$ in $\mathrm{Vec}_A$ is the product of the single-coordinate sites, and the two bond formulas give coordinate sums. This equality on open words gives the actual translated seams by A1. Apply §1, including its identification of the full paired word matrices and punctures.

**⟨1⟩QED.** The odd strand generates all simples by its square. Apply PR81 and PR80 with steps 2–3. The chemical coefficient uses the fixed limit with the explicit error of PR80.1. The source speed gives $\lambda=3/4$, and PR80.4 adds one to each paired charge.

**Where the factorisation ends.** A single strand count and one seam rotation control the full chain of §2. The odd sector need not split into independent fluctuations for each coordinate. Already the interval algebra on two cells contains a matrix between $x\otimes x$ and the even summands of $x^2\otimes x^2$ with the same output. PR80.2 handles those matrices, and PR1 yields physical products and time for the word and regular height algebras. The product claim in step 3 concerns the paired input only.

## 3. A finite change of category

**Inputs.** Let $B$ be finite abelian with nondegenerate symmetric bicharacter $\beta$. A subgroup $J$ is Lagrangian here if $J=J^\perp$ for $\beta$, where orthogonality means the pairing is one. Put $s=|J|=\sqrt{|B|}$ and
$$
          Q=\bigoplus_{j\in J}j
$$
with multiplication by addition divided by $\sqrt s$ and unit $\sqrt s$ times the inclusion of zero. Use the tensor order of [PR44 §1](annular-controls.md#1-recutting-across-the-two-corners) for the $1,Q$ bimodule corners, and the accepted [S2](../reviews/reconstruction/descent-cross-check.md#s2-a-unitary-two-object-2-category-supplies-the-pr14-context) and [S3 repair](../reviews/reconstruction/descent-supplements.md) in [PR69 §3](group-theoretical.md#3-proof). For the change from a pointed ambient category to the present one, we give the checks below. Use [Chen–Hernández Palomares–Jones–Penneys, Definitions 3.14, 3.17–18, Facts 3.15–16 and Remark 3.19, pp. 16–18](https://arxiv.org/pdf/2105.12010#page=16) and [Penneys, Corollaries 3.26 and 3.29, pp. 17–18](https://arxiv.org/pdf/1808.00323#page=17).

**Output PR86.3.** In $\mathcal T(B,\beta,\epsilon)$ the $Q$–$Q$ category is pointed, for either sign $\epsilon$. The bimodule $v$ supported on the odd simple with trivial actions before normalisation has $v^2=Q$ and triple associator $\epsilon$ under this identification. The category $\mathcal T(B,\beta,\epsilon)$ admits a passing interaction at speed $4\pi$ on large even rings.

**⟨1⟩1.** The $1,Q$ corners give the compatible context of PR44. This remains true for the same algebra in a larger unitary fusion category containing these even labels as a full untwisted pointed subcategory.

> **⟨2⟩1.** $Q$ is a connected Q-system and the four categories of dagger bimodules with the relative product give a finite semisimple unitary two-object category.
>
> **Proof.** Each group element has $s$ factorizations, so the multiplication is coisometric. The Frobenius coefficient from $(j,k)$ to $(l,m)$ is $1/s$ on $j+k=l+m$ and zero otherwise on either side. The unit laws and connectedness follow from the identity grade. Use the cited Q-system construction. Intertwiners are closed under adjoints, and relative products split the separability projections. For $P,R\in\{1,Q\}$ each $P$–$R$ bimodule on $X$ is a summand of the free one $P X R$ by the combined action and its bimodule adjoint. This is the S3 repair step 3 substep 1, using the finite list of ambient simples for $X$ in the free generators, in place of the list of group elements. Finite-dimensional endomorphism algebras and splitting their projections give the asserted finiteness and semisimplicity.
>
> **⟨2⟩2.** Both units are simple and the category is rigid with the required trace conventions.
>
> **Proof.** A bimodule endomorphism of $Q$ is determined on its one-dimensional unit channel. As in the S3 repair step 3 substep 2, the arrows $b={}_QQ_1$ and $\bar b={}_1Q_Q$ are dual via the unit and the adjoint of multiplication. Their zigzags reduce to the unit laws using $\bar b\otimes_Q b=Q$ via multiplication. Every free generator is a product of the ambient objects and these arrows. Taking dual idempotents gives duals of their summands. Use the balanced spherical structure of the cited Penneys corollaries on the linking multitensor category, with equal weights on the two simple units. The scalar closures agree on homogeneous corners, and nesting gives the two partial trace identities, exactly as in step 4 of the S3 repair.
>
> **⟨2⟩QED.** The two-object category has a nonzero connecting arrow. Apply S2 for the compatible unitary crossings, also in the reverse direction by exchanging the two objects. The construction in this step uses only the full even subgroup algebra and rigidity and finiteness of the ambient category.

**⟨1⟩2.** Every simple $Q$–$Q$ bimodule in $\mathcal T(B,\beta,\epsilon)$ is invertible.

> **⟨2⟩1.** All simple bimodules have underlying dimension $s$.
>
> **Proof.** The two grading parts are preserved by both actions. Restore the unscaled multiplication and actions by multiplying by $\sqrt s$. On an even object the two $J$ actions translate grades, commuting by the trivial even associator. Each simple is on one coset. Transporting its multiplicity spaces by the left action identifies the right action followed by inverse left translation with a representation of $J$ on one fibre. It is one dimensional by simplicity and commutativity of $J$. On copies of the odd simple the two actions are ordinary representations of $J$, commuting because the mixed associator on $J\times J$ is $\beta|_{J\times J}=1$. They again have simultaneous one-dimensional character spaces. In both cases an invariant summand gives a bimodule summand by the adjoint closure in step 1. Thus the even simples have $s$ one-dimensional grades and the odd simples have one copy of the object of dimension $s$.
>
> **⟨2⟩QED.** The underlying object of a bimodule $M$ is $\bar b M b$, by the unit property of the regular relative actions. Its dimension equals $s$ times its corner dimension, since $d_{\bar b}d_b=d_Q=s$. Hence each simple has corner dimension one and is invertible by rigidity.

**⟨1⟩3.** The specified $v$ is an odd invertible with square $Q$ and the stated associator.

> **⟨2⟩1.** On the odd simple use the identity action on each $j\in J$ divided by $\sqrt s$ on each side. The balanced product $v\otimes_Q v$ is the orthogonal sum of exactly the grades of $J$, with the regular actions.
>
> **Proof.** The commuting trivial actions obey the unit and associativity laws and are coisometries by the normalisation. The module Frobenius identities follow directly from the group multiplication, or Facts 3.16 above. On the ambient square the separability projection in grade $g$ is
> $$
>                     s^{-1}\sum_{j\in J}\beta(j,g)
>                              =1_{g\in J}
> $$
> by the associator at $(x,j,x)$ and the two action coefficients (inverting the pairing gives the same sum). The surviving grades are shifted on the left and right with coefficient $1/\sqrt s$, since $(j,x,x)$ and $(x,x,j)$ only match the grades. This is $Q$ with its regular actions.
>
> **⟨2⟩2.** The scalar on $v,v,v$ is $\epsilon$.
>
> **Proof.** For either bracketing the relative product embedding into the ambient triple sends the resulting odd simple to the uniform unit vector on the $J$ channels. Indeed the inner pair includes the grades from ⟨2⟩1 and the outer inverse unitor is the adjoint of the normalised action. The relative associator is the compression of the ambient one under these embeddings by the balanced composition. The entry is
> $$
>              \frac1s\sum_{j,k\in J}\frac{\epsilon}{s}
>                             \overline{\beta(j,k)}=\epsilon .
> $$
>
> **⟨2⟩QED.** The product identification in ⟨2⟩1 uses the ordinary unitors at $Q$, so ⟨2⟩2 measures the associator with the unit normalised.

**⟨1⟩QED.** A finite pointed unitary category is given by its group of simples and a normalised unitary scalar associator in chosen product bases, a cocycle by the pentagon. Apply [PR55.2](twisted-descent.md#2-the-interaction) to this nontrivial pointed corner using the binary replacement in [PR69 §3 steps 2–3](group-theoretical.md#3-proof). Apply PR44 in the reverse context of step 1 to return to $\mathcal T(B,\beta,\epsilon)$. The hypotheses and time scale are unchanged. This also covers $s=1$ directly by the pointed result.

## 4. Reduction by an isotropic subgroup

**Inputs.** Let $K\le A$ satisfy $\chi(K,K)=1$, put $H=K^\perp/K$ with its induced bicharacter $\eta$, and suppose a passing interaction is given in $\mathcal T(H,\eta,\nu)$, rescaled to speed $4\pi$. For a trivial quotient use the pointed convention in §1. Write $A^-$ for $A$ with the inverse bicharacter. Orthogonal sums of paired groups use the product bicharacter.

**Output PR86.4.** There is a passing interaction in $\mathcal T(A,\chi,\nu)$ with speed $4\pi$ on the source schedule restricted to even multiples. A source of range at most four gives range at most four. The site can have multiplicities.

**⟨1⟩1.** The diagonal grading subcategory in the product of two Tambara–Yamagami categories is the Tambara–Yamagami category of the orthogonal sum, with product sign.

**Proof.** Keep pairs of even objects and the pair of odd simples. These generate precisely that full subcategory by the square of the odd pair. The identifications and phase matrices of §1 multiply. In particular the triple matrix is the tensor product of the two Fourier matrices with the stated sign and normalisation. The correspondence preserves the splitting metrics.

**⟨1⟩2.** There is a passing interaction on
$$
                \mathcal P=\mathcal T(A\oplus A^-\oplus H,\nu)
$$
where the bicharacter is implicit.

**Proof.** The diagonal in $A\oplus A^-$ is Lagrangian by nondegeneracy. Apply §3 at positive sign on that group, take the product with the given passing chain on $H$ using §1, then pass to the diagonal grading subcategory by [PR60 §§3–4](subcategory-transfer.md). Use step 1. All applications are to nontrivial categories.

**⟨1⟩3.** In $B=A^-\oplus H$ the graph
$$
                     J=\{(a,a+K):a\in K^\perp\}
$$
is Lagrangian.

**Proof.** The two pairings cancel on this graph. For every subgroup $L$ one has $|L^\perp|=|A|/|L|$, by summing $\chi(g,h)$ over $g\in A,h\in L$ in either order. Thus $(K^\perp)^\perp=K$, proving nondegeneracy on the quotient, and $|J|^2=|A|\,|H|=|B|$. Apply the same size identity in $B$.

**⟨1⟩4.** The bimodule corner of $\mathcal P$ for the algebra on $J$ contains a full copy of $\mathcal T(A,\chi,\nu)$.

> **⟨2⟩1.** Present $\mathcal P$ by step 1 inside $\mathcal T(A,\chi,\nu)\boxtimes\mathcal T(B,\beta,+1)$, $\beta=\chi^{-1}\boxtimes\eta$. Use $1\boxtimes Q$ from §3 on $J$. The corner embeds fully into the product of the first factor and the $Q$–$Q$ corner of the second, retaining the matching parities.
>
> **Proof.** All underlying objects of the subcategory have matching parity in the two coordinates. Action maps by the algebra affect only the second coordinate, preserving parity. Splitting into first-coordinate simples gives a bimodule on each second-coordinate multiplicity object. Conversely such pairs with matching parity and their direct sums are bimodules in the full subcategory. The intertwiner equations split the same way. The balanced projection on a pair of product objects is the identity on the first coordinate and the balanced projection on the second. Its image still has matching parity. Thus the relative tensorator and associator are the coordinate products.
>
> **⟨2⟩QED.** In the second corner retain $Q,v$ of §3. They form the untwisted pointed category of order two because $v^2=Q$ and the triple scalar is $+1$. The matching subcategory on $(g,Q)$ and $(x,v)$ therefore has the tensor data of the first factor, including its original sign.

**⟨1⟩QED.** Step 2 supplies the source in $\mathcal P$. The algebra $1\boxtimes Q$ is supported entirely on its even untwisted grades. Use §3 step 1 and PR44 to pass to the corner, then PR60 to the full subcategory of step 4. The equivalences use unitary splitting coordinates, so the transported choices are words as in PR54. In PR44 and PR60 the common ground subtraction and speed are preserved, and the range becomes at most the maximum of the original range and two. The pointed prescription used in step 2 has range three. All choices of joins, lengths of padding and finite penalties in those results are made before taking the size limit. PR1 applies to the actual regular heights of the final category.

## 5. Scope and the failed minimum-dimension rule

**Inputs.** Use §§1–4. A primary component means the subgroup of elements of prime-power order at that prime, including the identity. Assume that for each prime other than two and three the corresponding primary component has a Lagrangian subgroup for its pairing.

**Output PR86.5.** The input admits a passing interaction of range at most four on large multiples of eight. This includes all the groups stated in the introduction. For arbitrarily large cyclic orders $n$ it also gives passing interactions on $\mathcal T(\mathbb Z/n,\chi,\nu)\boxtimes\mathrm{Vec}_{G}$ for the nonabelian group $G$ of order $21$, the inputs of [Theorem X](../reviews/reconstruction/interaction-cross-check.md#theorem-x-inputs-on-which-the-rule-fails).

**⟨1⟩1.** There is an isotropic $K\le A$ with $K^\perp/K$ a product of elementary abelian two- and three-groups.

**Proof.** Different primary components are orthogonal. Use the given Lagrangians outside two and three. On each remaining component choose a maximal isotropic subgroup by finite search. In the nondegenerate quotient there is no nonzero isotropic element, since its cyclic subgroup would lift to a larger isotropic subgroup. If $g$ there had order $p^m$ with $m\ge2$, then $p^{\lceil m/2\rceil}g$ would be nonzero with self-pairing one. Thus the exponent divides $p$. Take the sum of the chosen subgroups.

**⟨1⟩2.** The claimed cyclic orders and their products with $\mathrm{Vec}_G$ are covered.

**Proof.** For order $n=u^2q$ with $q=1,2,3,6$, the subgroup of order $u$ is isotropic. Indeed its generator is $uq$ times a generator of the cyclic group and $(uq)^2$ is divisible by $n$. The orthogonal quotient has order $q$. Apply §2 for nontrivial quotients and the pointed result of §3 for $q=1$, then §4. Use §1 with [PR52.3](group-transport.md#3-spectral-control-and-local-preparation) and the [PR65.3](free-preparation.md#3-passing-to-signed-permutations-and-the-word-chains) replacement on $\mathrm{Vec}_G$. In particular $n=2u^2$ is unbounded, gives nonintegral $d$ and needs no ternary crossing input.

**⟨1⟩QED.** Step 1 with §2 or the pointed result supplies the general quotient input of §4. Use step 2 for the overlap. For fixed tables the subgroup choices are finite, and all auxiliary bicharacters, signs and actions used in §4 are specified by these tables.

**Comparison.** The obstruction in Theorem X and its [scope review](../reviews/reconstruction/interaction-obstruction.md) concerns the least-dimension two-type choice of [PR61 §5](interaction-seed.md). The constructions above do not minimise that dimension. The elementary input exchanges two different lengths and resolves the even bond by individual coordinates. At general cyclic orders the reduction uses actual join penalties, and the external group has its own passing factor. No lower bound on the gap of the PR61 interaction is inferred, and none of our proofs uses Theorem X. For the product with $\mathrm{Vec}_G$, §1 gives a product on the physical lattice with its full interval matrices. This product statement does not turn the internal length decomposition of §2 into a restriction of the word algebra.

**Open.** The first unsupplied cyclic prime input in this route is five. The isotropic reduction does not supply a passing bond for that anisotropic factor.
