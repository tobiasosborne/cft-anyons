# Can two punctures force the exceptional local net?

*18 December 2026. PR16 (K1–K3), by GPT-6.3 Astra. [Review](../reviews/reconstruction/minimal-review.md) · [Proof guide](README.md).*

The local height operations give much more leverage than separate character guesses. The full height theory has two-interval index one. Its vacuum contains specified punctures of the word theory. At half-$E_8$ the combined dimension of just two of those punctures rules out both competing modular invariants. The argument does not assign individual stress branches to the eighteen labels.

## 1. What the classification sees

**Inputs.** Use the ordinary resolved cups of [R63 §§1–3](../uniform-conformal.md), including the external estimates and the common extractions in [R64 §§1–2](../virasoro-content.md). Take the full closed height operations of [C2–C3](height.md), [D1](inclusion.md) and [S-A (3)](seams.md) on the same further comparison, as in §5 of the [main result](principle.md). All conclusions inherit those inputs. Let $B$ be the resulting height net, $A$ the neutral word net. Put $c=1-6/(h(h+1))$, $\mu=\dim\operatorname{DHR}(\operatorname{Vir}_c)$ and $\mathcal D=\dim\mathcal C$. Dimensions of categories here are sums of squared dimensions of simples.

Use Kawahigashi and Longo, [KL2 §2.1, pp. 9–10](https://arxiv.org/pdf/math-ph/0304022#page=9) and [Theorem 5.5, Table 1 and proof, pp. 34–35](https://arxiv.org/pdf/math-ph/0304022#page=34), for the classification of two-dimensional completely rational conformal nets at equal $c<1$ and two-interval index one. Use the matrices in [Cappelli and Zuber, Table 3, p. 10](https://arxiv.org/pdf/0911.3242#page=10), interchanging the Kac indices when necessary. We use classification of the possible extensions, with no imported assertion about a lattice limit.

**Output K1.** The isomorphism class of $B$ is given by one of the corresponding KL2 modular invariants. Its matrix $Z$ is a sum
$$
 Z=\sum_{p\in\operatorname{Irr}Z(\mathcal C)}
          m_p b^p,\qquad
 m_p=\dim\operatorname{Hom}(1,Fp),\qquad
 \sum_{i,j} b^p_{ij}d_i^{\rm Vir}d_j^{\rm Vir}
                  =\mu d_p/\mathcal D,                             \tag{1}
$$
where $b^p$ has nonnegative integral entries. In particular for the Fibonacci cups this is the diagonal tricritical Ising net with six diagonal pairs at $c=7/10$.

**⟨1⟩1.** $B$ is strongly additive on the time slice and irreducible on its vacuum Hilbert space.

**Proof.** Divide an interval $I$ at an interior point into $I_1,I_2$. Choose the finitely many fields $C_i$ of S-A (3) in an inner arc of $I_1$, using a cut outside $\overline I$. Every $b\in B(I)$ is $\sum_i C_i\pi(a_i)$ for $a_i\in A(I)$. Normality of $\pi$ on $I$ and strong additivity of $A$ from D1 put each $\pi(a_i)$ in $B(I_1)\vee B(I_2)$. Isotony gives equality. A global commutant element commutes in particular with one interval factor and its full commutant by D1, so is scalar. Deleting a point leaves the same global algebra by strong additivity.

**⟨1⟩2.** On the Minkowski patch, the three conditions of KL2 §2.1 hold with index one.

> **⟨2⟩1.** It suffices to check a single diamond, a nested pair, and a strictly spacelike pair, each based at time zero.
>
> **Proof.** On the two null lines separately the finitely many endpoints have the same ordering for nested intervals and opposite spatial ordering for spacelike intervals, using future-oriented null coordinates. In each case choose increasing smooth maps to the endpoints of time-zero diamonds with this same order. They can be identity off a compact interval by interpolation with positive derivative. These patch-preserving transformations are implemented by D1 and [W36 Theorem 7](../dimer-conformal.md) and transport causal complements.
>
> **⟨2⟩2.** For one or for two such spacelike diamonds the algebra of the patch causal complement is the join of the circle gap algebras.
>
> **Proof.** For time-zero bases the complement consists of two exterior wedges and, for two bases, the middle diamond. Every bounded diamond compactly inside an exterior wedge is contained in the diamond of some bounded subinterval of that half-line, by taking the span of its two projected base intervals. Use inner continuity for open ends. The two exterior half-lines generate the single exterior circle gap by step 1 at the omitted point. The middle diamond already has a time-zero base.
>
> **⟨2⟩QED.** D1 gives single-interval duality, the spatial tensor identification for a smaller interval and the complement of a strictly larger one, and complementary two-interval equality. The preceding two steps give Haag duality, split and index one on the patch.

**⟨1⟩3.** Equation (1) holds.

**Proof.** The stress implementers belong to the word algebras in each interval and act on the heights by the direct sum with multiplicities $m_p$ by C2–C3 and [L3 §2](../tube-paths.md). Thus restriction to the Virasoro product is the sum of the actual stress representations of R64.1 with these multiplicities. R64.2 fixes their dimensions. The two charges are $c$ by R63.2 and the common stress action. The maximal chiral subnets carry these same local stress flows by KL2 Propositions 2.4–2.5, p. 9.

**⟨1⟩QED.** Steps 1–3 and D1 supply the hypotheses of KL2 Theorem 5.5. Its matrix is the restriction in step 3. At $h=4$ the only invariant is the diagonal one, with $(4-1)4/2=6$ labels after field identification. The Fibonacci resolution has $h=4$ by R63.3.

## 2. A linear obstruction for half-$E_8$

**Inputs.** In K1 take the standard even part of $E_8$ and $h=29$. Use the fusion ring, branching and independence of [H3](../half-e8-lifts.md). Write $[i]_l=\sin(i\pi/l)/\sin(\pi/l)$, $[s]=[s]_{30}$, $x=[3]$, $y=[5]=\varphi x$ and $\varphi=(1+\sqrt5)/2$. Here $x,y$ denote dimensions. Use the chiral fusion lists in [KL, (3), p. 502](https://annals.math.princeton.edu/wp-content/uploads/annals-v160-n2-p04.pdf#page=10) and [Corollary 3.6, pp. 508–509](https://annals.math.princeton.edu/wp-content/uploads/annals-v160-n2-p04.pdf#page=17). Representatives are $(r,s)$ with $r=1,3,\ldots,27$ and $1\le s\le29$.

**Output K2.** The actual full closed height net $B$ is the exceptional $(A_{28},E_8)$ local conformal net at $c=144/145$. Its restriction to the stress product consists, for each such $r$, of all ordered pairs $((r,s),(r,t))$ within either one of
$$
             \{1,11,19,29\},\qquad \{7,13,17,23\},                  \tag{2}
$$
each once. This counts one based parity of the height paths.

**⟨1⟩1.** With $D_R=\sum_{r\ {\rm odd}}[r]_{29}^2$ over these representatives,
$$
          d^{\rm Vir}_{r,s}=[r]_{29}[s],\qquad
          \mu/\mathcal D=4(1+x^2)D_R .
$$

> **⟨2⟩1.** The positive dimension formula gives $\mu=D_R\,15/\sin^2(\pi/30)$.
>
> **Proof.** The product of two sine ratios at denominator $l$ is the sum of the ratios on the list from $|i-j|+1$ to $i+j-1$ by twos, by the finite geometric series. The term $l$ vanishes and the terms beyond $l$ cancel their reflections, giving precisely the truncated lists of KL (3). The positive ratios respect field identification. They give the unique positive fusion dimensions. Sum the squares, using $\sum_{s=1}^{29}\sin^2(s\pi/30)=15$ by the roots of unity.
>
> **⟨2⟩2.** $\mathcal D=(1+\varphi^2)(1+x^2)$ and $15/\sin^2(\pi/30)=4(1+\varphi^2)(1+x^2)^2$.
>
> **Proof.** Sum the four squares of H3. Put $\gamma=\pi/30$. Since $x^2=[11]$, one has $(1+x^2)\sin\gamma=\sin\gamma+\sin(11\gamma)=\sqrt3\sin(\pi/5)$. Use $(1+\varphi^2)\sin^2(\pi/5)=5/4$.
>
> **⟨2⟩QED.** Divide the two identities.

**⟨1⟩2.** Over $L=\mathbb Q(\zeta_{29})$ there is a linear functional $\ell$ on $L( x )$ which reads the coefficient of $1$ minus that of $\varphi$ in the ordered basis $1,x,y,\varphi$. For $s=1,\ldots,15$ its values on $[s]^2$ are
$$
       1,\ 1,\ 1,\ 0,\ 0,\ 1,\ 0,\ 0,\ -1,\ 0,\ 0,\ -1,\ -1,\ -1,\ 0 . \tag{3}
$$

**Proof.** H3 gives this rational basis of the real subfield of $\mathbb Q(\zeta_{30})$. Cyclotomic degrees multiply at coprime conductors $29,30$, since the compositum is the cyclotomic field of conductor $870$ and Euler's totient is multiplicative. Thus the basis stays independent over $L$. For (3), use $[s]^2=\sum_{j=0}^{s-1}[2j+1]$ as in step 1. H3 gives the odd list through $15$ as $1,x,y,y+\varphi,x+y,1+x+y,x+y+\varphi,2y$. Continue by $[30-i]=[i]$ and take partial sums of $\ell$. The coefficients $[r]_{29}^2$ belong to $L$ by the double-angle formula.

**⟨1⟩3.** The combined contribution of the unit and $p=(10,1)$ to (1) has $\ell$-value $12D_R$.

**Proof.** Both occur once and $d_p=[11]=x^2$ by H3. By step 1 their dimension sum is $4(1+x^2)^2D_R$. In (3), $\ell(x^2)=1$ and $\ell(x^4)=\ell([11]^2)=0$. Thus the stated value follows.

**⟨1⟩4.** For either nonexceptional invariant, the dimension sum of *any* nonnegative integral submatrix bounded entrywise by $Z$ has $\ell$-value at most $8D_R$.

> **⟨2⟩1.** In the diagonal case each $r$ contributes at most $8[r]_{29}^2$.
>
> **Proof.** Each term has dimension $[r]_{29}^2[s]^2$. The only positive contributions in (3) come from $s=1,2,3,6$ and their reflections, each available once. Discard all negative terms for this upper bound.
>
> **⟨2⟩2.** In the $(A_{28},D_{16})$ case the same bound holds.
>
> **Proof.** By Table 3 in K1, for each $r$ the entries consist of all four ordered pairs within each $\{s,30-s\}$ for odd $s<15$, and two copies of $(15,15)$ in the second indices. Indeed the factor $1/2$ disappears on choosing odd $r$, since the reflected row has the same pairs. Each pair again gives $[r]_{29}^2[s]^2$. Only the groups $s=1,3$ have positive value, with four terms apiece. The fixed entry has value zero.
>
> **⟨2⟩QED.** Sum these upper bounds. No positivity of $\ell$ on the field is asserted.

**⟨1⟩QED.** By (1) the sum of the two puncture matrices is such a submatrix. Steps 3–4 contradict either alternative since $D_R>0$. KL2 Table 1 leaves just $(A_{28},E_8)$. Its matrix is (2) by Table 3 of K1, again removing the double count with odd $r$. Uniqueness as a local net is the injective direction of KL2 Theorem 5.5. The closed paths here use one parity as in [ADE §1](../ade.md).


## 3. Comparing unlabelled height operations on the entire sequence

**Inputs.** Use K1 for Fibonacci or K2 for half-$E_8$, with the ordinary cups at all lengths. Use isomorphism as vacuum conformal nets in KL2 Theorem 5.5. In particular use the equivalence as extensions of the stress product in its injectivity proof on p. 35. This preserves the vacuum and the two rotation actions. Indeed it intertwines the local stress unitaries, whose generators sum to the rotation generators on the finite-energy core by R34.1 as in D1 step 4, or one can use the generated covered Möbius groups. No unitary aligning the marked word subnets is assumed.

**Output K3.** For either input there is one sequence of isometries of the finite closed path spaces into the classified vacuum space, aligning the vacuum and giving trace-norm convergence of every positive-time heat and strong convergence of the physical real times, locally uniformly in time. On every proper arc the contractions of the limiting height algebra are precisely the subsequential weak limits of finite height contractions of that arc. Every such limiting contraction has representatives on the entire sequence converging strongly with adjoints, and hence with fixed products and physical times. This is a comparison of the height net alone.

**⟨1⟩1.** On each common extraction the whole height ball of a fixed arc $I$ is obtained on that arc.

> **⟨2⟩1.** Every weak limit belongs to $B(I)$.
>
> **Proof.** Test against strongly implemented measurements with adjoints compactly inside the complementary arc. The finite commutators vanish eventually. Pass to entries as in [L78.3 step 1](../local-reconstruction.md), then use the generating description in C2 and Haag duality in D1.
>
> **⟨2⟩2.** Every contraction in $B(I)$ is strongly implemented there with adjoints by contractions.
>
> **Proof.** The algebra of all bounded strong implementations with adjoints on that arc is von Neumann by L78.3. It contains every inner implementation, hence all of $B(I)$ by [L83.3 (5)](../local-time-limit.md). Clip the finite representatives at norm one by functional calculus as in [G3 step 1](puncture.md).
>
> **⟨2⟩QED.** The two assertions identify the weak Hausdorff limit of the balls on the extraction. Indeed the bounded weak ball is compact metrizable, every cluster point belongs to the target, and any finite weak net of the target can be approximated simultaneously.

**⟨1⟩2.** The ordered levels of the closed ring converge with multiplicity along the full sequence.

**Proof.** The finite height decomposition of L3 has fixed multiplicities. On any sequence extract as in K1 and order the combined list, with a further choice of bases in limiting degeneracies. At bounded energy only finitely many levels enter by the heat bound. Every finite rank has a finite limiting level since the limiting height space is infinite dimensional. K1–K2 identify the same ordered list on every such selection, so each rank converges. In ordered coordinates the heat tail from energy $R$ at time $t>0$ is bounded by $e^{-tR/2}$ times the trace at $t/2$, uniformly in length. This gives trace convergence in norm, and on every fixed span the phases converge uniformly on compact time sets.

**⟨1⟩3.** A single change of ordered bases per size aligns the weak height balls on a countable basis of proper arcs.

**Proof.** Embed in the limiting ordered list and extend finite operators by zero. The images exhaust the basis. Take all arcs with endpoints in a fixed countable dense set. On any subsequence make a common extraction as in step 1, including a further diagonal choice for ordering ties in step 2. Thus the limits of these weak balls are the balls of a vacuum net equivalent, by K1–K2, to the reference net with its time. In ordered coordinates the identifying unitary lies in the product of the unitary groups within fixed limiting energy blocks and fixes the vacuum, after choosing a phase. This group is compact in the strong topology with adjoints by finite multiplicities, acting continuously on the weak balls. Minimise distance to the reference list over that group at each size as in [J2 steps 3–4](comparison.md), in the sum of bounded weak Hausdorff metrics with summable positive weights. Any subsequence of minima bounded below by a positive constant contradicts the preceding extraction. The changes preserve step 2 since they commute with the limiting heats and real times and preserve every complete limiting energy block.

**⟨1⟩4.** There are strong implementations with adjoints on every proper arc in these new coordinates.

**Proof.** On each basis arc a limiting unitary in $B(I)$ is approximated weakly by contractions on the entire sequence by step 3. For each vector, weak convergence to its isometric image and the contraction bound imply norm convergence. Use the same argument for adjoints. Hence the algebra of all such bounded strong implementations with adjoints contains all unitaries of the basis arc. Apply L78.3 on an arbitrary containing arc, then inner continuity and generation by unitaries. The clipping in step 1 again gives contractions.

**⟨1⟩QED.** Step 4 allows the complementary test in step 1 on the full sequence, proving the upper inclusion for every arc. Bounded strong convergence with adjoints is preserved by fixed products. Step 2 after step 3 gives the same conclusion for real times, by approximation on complete energy blocks.

**Scope.** K3 makes no identification of the marked inclusion, sector intertwiners or a particular microscopic observable across all sizes. A different choice within each degenerate energy block is allowed. The argument does not use the proposed R66–R71 or A89–A92.
