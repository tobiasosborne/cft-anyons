# A fusion-chain realisation of the half-$E_8$ double

*16 December 2026. T21, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/exceptional-chain.md).*

**Question.** Can the local observables on the finite-energy tower of $Y=1\oplus x$ have the entire half-$E_8$ double as their sector category?

**Theorem under the inputs below.** On the standard unitary half-$E_8$ even part, group 21 consecutive $Y$ slots into a cell. The explicit local Hamiltonian below has an operator-algebraic scaling limit on the support of its positive-time heat. The limiting spacetime net has $c_L=c_R=14/5$ and time slice
$$
 B_{D_{16}}(I)\ \bar\otimes\ \mathcal A_{G_2,1}(-I).
$$
Its DHR category of finite statistical dimension, in the orientation of [H6](half-e8-channel.md), is
$$
 Z(\operatorname{Ad}(E_8))\simeq\operatorname{Ad}(D_{16})\boxtimes\mathrm{Fib}^{\rm rev}.
$$
This statement uses the reviewed results [T15](wick-penalty.md)–[T20](wick-fusion.md). It concerns the sector theory of a **nonchiral** scaling limit. The earlier central-charge-eight chiral comparator of [H7](half-e8-channel.md) has the same braided category.

## 1. Prescription

Start with $b=x$, $d_x=[3]>\sqrt2$ and the lift $1\oplus(2,1)$ of [H10](generator.md). Use the neutral ring $\operatorname{Hom}(1,Y^{\otimes21n})$ with $4\mid n$ and the hopping and triple word cost of [T20 §1](wick-fusion.md). One may take $\mu=1$. Double from sufficiently large $n$. Each of the 21 orbital positions in a cell supplies two real fermions per edge in the [T15](wick-penalty.md) coordinates. Use the same ordering on every cell. Impose these three Hermitian densities:

- On the direct edge take $S=D-T$ for 14 successive real spin-one triplets under the same $\mathfrak{su}(2)$.
- On the reflected edge take $S=D-T$ for the real seven of $\mathfrak g_2$ in positions 1 through 7 with 35 trivial real spectators.
- On the reflected edge impose also the number current of complex flavour five, the pair of real positions 9 and 10.

Here $D$ is the free stress of all 42 real fermions on that edge. The current matrices and completely normal-ordered formula for $T$ are in [T17 §1](exceptional-kernel.md). Apply the finite filter and stencil of T15 to each density. Use the buffered lift of each **individual** density in T20, then take the positive Fourier sum T20 (1). The interaction range in slots is $O(\log n)$, the translation period divides four cells, and the strengths depend on $n$. This is a different interaction from the [21-slot branching model](branching-limit.md), although the slots and the free band are the same.

## 2. Why these parameters

On the direct edge each triplet contributes two to the affine level. At level 28 the only two highest weights that can have zero discarded energy are the vacuum and twice-spin label 28. The latter is a determinant at free grade seven. The two other integral-weight candidates, 10 and 18, would require more magnetisation than the available fermions can supply. On the reflected edge the seven-dimensional representation has level one, and the nontrivial affine primary of weight $2/5$ cannot have the same weight as a free NS state. Thus the two edges keep different algebras at the same central charge. The number test excludes the periodic band and costs zero on the desired NS kernel.

More precisely [T17](exceptional-kernel.md) proves the stated affine decompositions and supplies the real Wick inputs. [T18](exceptional-net.md) identifies the local chiral nets of those subspaces, including the bounded even lifts reducing each kernel. This verifies both hypotheses of [T16 §1](wick-tower.md). By T15, T16 and T20 the limiting heat has exactly their product vacuum space as support, the ground vectors converge and the limiting dynamics and sampled spatial translations agree. For an arc the limiting observable algebra is the restriction of the tower algebra reducing the heat support. It also equals the whole compressed set, with the vacuum test of T16. The two chiral factors give the spacetime net. Finally [T19](exceptional-double.md) classifies all its DHR sectors and checks the orientation against [Bischoff, Corollary 4.7, pp. 10–11](https://arxiv.org/pdf/1506.02606#page=10). There are 18 simples.

## 3. Other inputs for the same construction

The prescription accepts a pair of finite orthogonal actions and the site data in T20. For these additional rows the sector identification follows from T19 §3. Use T16's spin ring directly if no fusion site is specified.

| Target | Direct and reflected actions | Complex slots per cell | Charge per chirality |
|---|---|---|---|
| $Z(\mathrm{Fib})$ | Both use the seven of $G_2$ and three real spectators | $5$ | $14/5$ |
| $Z(\operatorname{Ad}(D_{p+2}))$, $p\ge2$ even | Both use $p$ triplets and two real spectators | $3p/2+1$ | $3p/(p+1)$ |
| $Z(\operatorname{Ad}(E_8))$ | As in §1 | $21$ | $14/5$ |
| Same vacuum target, smaller option | Two spin-two quintets and four triplets against the seven and 15 spectators | $11$ | $14/5$ |

In the first two rows take the number current on the final two spectator positions of the reflected edge. In the first row the Fibonacci site $1\oplus\tau$ of [T4](tricritical-fib.md) meets T20's requirements. The last row uses [T17 §3](exceptional-kernel.md#3-a-smaller-realisation) and T18's variant. Keeping the triplet model of §1 has the advantage of an explicit orthogonal group on the 14 columns.

## 4. Exact checks and boundaries

The [coefficient script](../scripts/exceptional_chain.py) gives the finite Wick input for §1. Run it with the optional flag below to list all quartics in increasing real-index order.

~~~sh
python3 -B scripts/exceptional_chain.py --terms
~~~

For $G_2$ let $C$ contract two-forms against T17's three-form. The seven rows have disjoint support and squared norm three. Thus the columns of $3I-C^t C$ have frame operator nine times the projection onto $\ker C$. The [exact tests](../tests/test_exceptional_chain.py) check the infinitesimal stabiliser, the rank of the frame and the basic-form normalisation. For triplets the frame consists of the three simultaneous infinitesimal rotations with factor two in the sum of squares. Expanding T17 gives 273 quartics on the direct edge and seven on the reflected one. On all 861 basis vectors of grade one in each branch, the Wick formula agrees with the independent current-square action. The kernels there have dimensions three and fourteen. These checks do not prove a spectral limit.

**Open.** This construction selects an engineered vacuum net and classifies its continuum sectors. The prescription uses the indicated affine actions as input. It has not extracted them from a general fusion table. The construction alone does not pass the original annular puncture morphisms through the physical projection, and it does not identify the unmodified nearest-neighbour chain.
