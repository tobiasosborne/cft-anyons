# What do both cylinder tests give on the periodic $3^{\mathbb Z_4}$ cup chain?

*18 December 2026. PR24, by GPT-6.3 Astra. [Review](../reviews/reconstruction/cup-cylinders.md).*

**Answer for zero coupling.** For every fixed positive aspect ratio, both numbers in [PR10 (4)](pressure.md#3-two-strict-purity-tests) tend to $1/(80+32\sqrt5)$. The threshold required there is $1/2$. Even on the unit puncture two states approach the bottom exponentially fast. This is a periodic obstruction. The pinned gaps of [A42](../path-gap.md) alone cannot give it.

## 1. Winding in the quantum expansion

**Inputs.** Use the [PR22](hyperbolic-row.md) and [PR23](massive-count.md) representations at even fine length $M$, $\delta=2\cosh\gamma>2$, on a finite connected simple bipartite graph of Perron value $\delta$ with $v$ vertices. Use microscopic time $T$ in $[aM,bM]$ with $0<a\le b<\infty$ fixed. The same $f$ as in PR22 §3 is used throughout. All exponential errors below are bounded in modulus by $C e^{-\kappa M}$ for some $C,\kappa>0$ depending on the fixed data and the aspect interval. The constants can change at successive uses.

Use the words in the expansion of $e^{TL_M}$. Draw a cup and cap at the bond of each event, vertical strands elsewhere, and close time. Give a word of length $j$ its coefficient $T^j/j!$ with bond positions specified and ordered. Let $l$ and $e$ count contractible and essential loops of this torus. The **loop weight** is the coefficient times $\delta^{l+e}$. Normalise every sum by $e^{TMf}$.

**Output PR24.1.** The normalised sum of loop weights on $e>0$ is exponentially small. On $e=0$ it is $2+O(e^{-\kappa M})$. Of this last mass, $1+O(e^{-\kappa M})$ comes from each possible colour of the exterior torus region.

**⟨1⟩1.** The untwisted arrow trace assigns the coefficient times $\delta^l 2^e$ to the word. With cut angle $\theta$, each essential loop of horizontal winding $s$ instead contributes $2\cos(\theta s)$.

> **⟨2⟩1.** A spin assignment with nonzero weight is an orientation of the loops. At an event with bottom-left and top-left letters $u,v$ the weight without seam phase is $\exp(\gamma(u+v)/2)$.
>
> **Proof.** Assign the positive sign to upward edges. The adjacent signs must be opposite both below and above an event, by $U=RR^*$ in PR22 §1. The bottom arc with left letter $+1$ makes a clockwise half-turn, and so does the upper arc with left letter $+1$. The other cases reverse those signs. Thus the product equals the exponential of $\gamma/(2\pi)$ times the total signed angle with clockwise positive.
>
> **⟨2⟩2.** The phase at the marked bond is $\exp(i\theta(u-v))$.
>
> **Proof.** The definition of $U_M$ in PR22 §1 gives this ratio. On the lower arc the signed spatial passage is $u$, and on the upper arc it is $-v$. Thus the phases multiply to the character of total horizontal winding.
>
> **⟨2⟩QED.** The contractible turns sum to one full turn with either sign, and an essential loop has turning number zero in its primitive cylinder, as in [A43.2 step 2](../heat-gluing.md). Sum the two orientations independently. The expansion at finite length is absolutely convergent by the local norm bound.

**⟨1⟩2.** The normalised sum of loop weights with nonzero **time** winding is exponentially small.

**Proof.** All essential loops are parallel by disjointness. Orient them towards positive time and sum both orientations of contractible loops. This selects positive contributions to the untwisted arrow heat trace at flux $r$ with $2r\ge e$, since the signed crossings of a time slice count the total time winding. Multiplying by $\delta^{2|r|}$ pays the entire omitted $\delta^e$. Apply the flux assertion of PR23.3.

**⟨1⟩3.** For pure space winding the normalised sum with weight $\delta^l 2^e$ times the word coefficient is exponentially small as well.

**Proof.** Subtract the arrow heat at $\theta=\pi/2$ from the untwisted heat. Each normalised total equals two up to exponential error by PR23.3. All differences of individual word weights are nonnegative by step 1. Pure spatial essential curves are primitive, hence $s=\pm1$ and their twisted factor vanishes. These terms are bounded by the difference of the two totals.

**⟨1⟩4.** Restoring the weight $\delta^e$ for every essential loop still gives exponential suppression.

**Proof.** By steps 1–3 the untwisted arrow trace on $e=0$ is $2+O(e^{-\kappa M})$ after normalisation. The height trace with both base colours gives exactly $v$ times those terms on the same event by [G4 §3 step 3](../graph-circle.md). Its entire normalised sum is $2v+O(e^{-\kappa M})$ by PR23.3. For $e>0$ the remaining terms have factor $\delta^l\operatorname{Tr}A^e$ with $A$ the adjacency matrix. The number of essential curves is even since the complementary regions have a consistent alternating colouring across interfaces. Thus $\operatorname{Tr}A^e\ge\delta^e$ by the symmetric matrix spectrum. Subtract the $e=0$ terms and use positivity.

**⟨1⟩QED.** When all loops are contractible the outside of the outermost disks is a torus with holes of one colour. Translation of every event by one fine position exchanges the two colour choices, preserving the coefficient and all loop counts. This is a bijection of words, without any requirement that the one-step shift act on a single puncture. Apply step 4.

## 2. Punctures and individual levels

**Inputs.** Use §1 with [G5](../alternating.md) and a simple half cell $u$ whose generated graph satisfies §1. Set $Y=u\bar u$, $M=2L$ with $L$ original cells and $Q=\delta^2$. Let $\mathcal C=\langle Y\rangle$, $\mathcal D=\sum_i d_i^2$ over its simples, and $z$ run over simple objects in $Z(\mathcal C)$. Denote by $L_{z,M}$ the sum of all fine cups on $K_z(Y^L)$, with the [A1–A2](../annulus-lattice.md) bends. Set
$$
     n_z=\dim\operatorname{Hom}(Fz,1),\qquad
     w_z=\operatorname{rank}\prod_{i=1}^{L} U_{2i}/\delta ,
$$
where the product denotes the product of the $L$ normalised projections $U_{2i}/\delta$. Use [A47 §§1–3](../torus-words.md) including its stated indicator inputs. The finite comparison of the two constant vectors is given here so it does not depend on the proposed square-torus asymptotics of [A109](../cellular-charges.md).

**Output PR24.2.** For all sufficiently large $M$, uniformly in the finite set of labels,
$$
 \begin{split}
 e^{-TMf}\operatorname{Tr}e^{T L_{z,M}} &= n_z+w_z+O(e^{-\kappa M}),\\
 n_1=w_1&=1,\qquad
       \sum_z d_z n_z=\sum_z d_z w_z=\mathcal D.                         \tag{1}
 \end{split}
$$
The $w_z$ are independent of $L$ and vanish unless $\theta_z=1$. Exactly $n_z+w_z$ eigenvalues, counted with multiplicity, lie within $C e^{-\kappa M}$ of $Mf$. All others are bounded above by $Mf-c_0$ with one fixed $c_0>0$.

**⟨1⟩1.** The graph $\Gamma$ of a word in A47.1 has rank one exactly when $e>0$. With $k$ connected components after time identification, $n_o,n_e$ the two event counts and $g$ the total genus of the thickened blue graph,
$$
                l+e=2k-2g-n_o+n_e,\qquad
                g=\mathbf1_{\{\mathrm{rank}\ \Gamma=2\}}.
$$

**Proof.** Start with $L$ vertical annuli. A cut increases Euler characteristic by one, and a bridge decreases it by one. The fine loops are exactly the common boundary of the blue and dual surfaces. An essential boundary component forces the annular case on both sides. Otherwise just one colour contains the outside torus with holes and the other is contained in disks. This is the surface argument of [A103.2 step 1](../vertex-winding.md) applied to cuts and bridges as in A43.2.

**⟨1⟩2.** On rank zero the trace of the word is $\delta^l n_z$, and on rank two it is $\delta^l w_z$. On rank one its absolute value is at most $C\delta^{l+e}$.

> **⟨2⟩1.** The empty graph has value $n_z$. The remaining cellular graph of A47.2 has value $w_z$.
>
> **Proof.** The empty graph is the trace on $K_z(1)$. For the cellular graph take the $L$ time circles with one bridge across every consecutive pair in cyclic order, in distinct time positions. It is connected with disk faces. Each bridge acts by $U_{2i}/\delta$ by A47.1, and these are commuting orthogonal projections because their fine pairs are disjoint, including across the recut. Thus its value is the stated rank. A47.2 identifies all cellular graphs, including different $L$. This proves independence of size.
>
> **⟨2⟩QED.** The diagram values are $Q^k n_z$ and $Q^{k-1} w_z$ by A47.2. Multiply by $\delta^{-n_o+n_e}$ and use step 1. On rank one use A47.3 and the same Euler count.

**⟨1⟩3.** The two weights have the normalisations in (1), and $w_z\ne0$ requires trivial twist.

> **⟨2⟩1.** $n_1=w_1=1$.
>
> **Proof.** The first equality is simplicity of the unit. Dropping the wrapped even projection leaves a one-dimensional image in $K_1$ by contracting the $L-1$ disjoint internal pairs, since $\dim\operatorname{Hom}(1,u\bar u)=1$. The disk matching of all even pairs is fixed also by the wrapped projection, by the disk rule of G5 §3 and [PR21.2 steps 1–2](matched-loops.md#2-vacuum-experiments). Only the single-ring matching argument of those steps is used.
>
> **⟨2⟩2.** Each vector is fixed by the torus quarter turn $C$ of [A52.1](../turned-ring.md).
>
> **Proof.** For the empty graph the rotation makes no change. The rotated cellular graph again has only disk faces and has the same value by the cyclic reading and cellular reduction of A47.1–2. The turn changes the vector to $C$ times the original by A52.1. The same cellular argument applies after a full shear. Realise the shear by moving the $L$ strands through one full spatial period in an empty time band of the grid. The bend insertions give a full turn, a scalar $\theta_z$ or its inverse by A1, so that scalar fixes $w_z$.
>
> **⟨2⟩QED.** Take the unit row of $C$ in [A60.1](../cup-pressure.md) on the two vectors. Apply the two substeps.

**⟨1⟩4.** Equation (1) holds.

**Proof.** Sum step 2 with the coefficients of §1. The two exterior colours have equal normalised weights $1+O(e^{-\kappa M})$. Rank one costs an exponentially small error by PR24.1. Use step 3.

**⟨1⟩QED.** Take the three times $M,2M,3M$ in (1). For each eigenvalue $E_j$ put $x_j=\exp(M(E_j-Mf))$. Thus
$$
       \sum_j x_j(1-x_j)^2=O(e^{-\kappa M}).
$$
For $x_j\le1/2$ their sum is exponentially small, so each corresponding $E_j$ is below $Mf$ by a fixed positive amount for all sufficiently large $M$. For $x_j>1/2$ the number is bounded by the first moment, and each $x_j$ is within $O(e^{-\kappa M/2})$ of one. Return to the first moment to obtain the integer count exactly for all large sizes. Take logarithms to get the claimed band, decreasing the exponent.

## 3. The two tests

**Inputs.** In §2 use [PR19](testbed.md) for $3^{\mathbb Z_4}$ with $u\bar u=1+\rho$, $d_\rho=2+\sqrt5$ and $\delta=\sqrt{3+\sqrt5}$. The rooted graph has four arms of length three. Use $N$ blocked cells of [PR20](cut-bonds.md), so $M=4N$. Let $F_z(N,T)$ be the heat traces and $W(N,T)=\sum_z d_z F_z(N,T)$ as in PR10, at coupling $\lambda=0$.

**Output PR24.3.** For every $b>0$, at all large even $N$,
$$
 \begin{split}
 \frac{W(N,2bN)}{W(N,bN)^2}
     &=\frac{1}{80+32\sqrt5}+O_b(e^{-\kappa_b N}),\\
 \frac{F_1(2N,bN)}{\mathcal D F_1(N,bN)^2}
     &=\frac{1}{80+32\sqrt5}+O_b(e^{-\kappa_b N}).
 \end{split}                                                          \tag{2}
$$
The unit ground is simple at finite size, but the scaled gap to the second unit state vanishes exponentially. On the closed height space of one base parity there are thirteen states in the thin band.

**⟨1⟩1.** The leading coefficients of $F_1,W$ relative to $\exp(T(4N f-N/\delta))$ are $2,2\mathcal D$ respectively, with exponentially small errors.

**Proof.** The common scalar is from PR20 (2). Apply (1), noting the complete sum over labels in $W$ and $n_1+w_1=2$. This works at the three required pairs of lengths and times since their aspects stay in a compact subset of $(0,\infty)$.

**⟨1⟩2.** The band counts are as stated.

**Proof.** On the unit use §2 with the finite ground simplicity of [G4](../graph-circle.md) and the unit embedding of PR21.2. Multiplying an exponentially small splitting by $N$ retains exponential decay after decreasing the rate. For heights apply PR23.3 with $v=1+4\cdot3=13$.

**⟨1⟩QED.** The common exponential cancels in each comparison of step 1. The leading value in each case is $1/(2\mathcal D)$ with $\mathcal D=4+4(2+\sqrt5)^2=40+16\sqrt5$. Use step 2. This rules out the first spectral hypothesis of [PR1](principle.md#2-a-criterion-for-any-unitary-input) itself at zero coupling, independently of any test on the vacuum response.

**Scope.** These conclusions use the exactly uniform negative cup sum. A fixed nonzero splitting of the $r_2$ channel changes the transfer problem. The exponentially small splitting here gives no uniform perturbative radius for individual eigenvectors.
