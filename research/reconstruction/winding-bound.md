# Can winding circuits bound a noninvertible puncture from both sides?

*19 December 2026. PR74, by GPT-6.2 Sol. Proposed.*

Under the two-direction critical crossing input of §1, the three-colour quantum Potts chain in $\operatorname{Rep}(S_3)$ has a noninvertible three-cycle puncture whose first energy is between $c/N$ and $C/N$ above the unit ground. The analogous transposition puncture has the same bounds. The mechanism uses positive spin and bond weights on the imaginary-time torus, with separate circuit events for the two inequalities. It uses no continuum Hamiltonian or limiting spectrum. The three-cycle puncture is the same label as in [PR73.3](noninvertible-twist.md#3-a-noninvertible-flux-with-an-exact-positive-gap-in-scaled-units), which uses a different interaction. The path of two-site compatible crossings in PR73 is impossible for this Potts interaction with the same two lifts.

## 1. A fixed three-colour Hamiltonian

**Inputs.** Let $V=\mathbb C^3$ with colour basis $|a\rangle$, $a=0,1,2$, and the permutation representation of $S_3$. Use one copy of each actual puncture as in [PR1 §1](principle.md#1-the-underlying-data) and the seam of [A1–A2](../annulus-lattice.md). Let $P$ be the orthogonal projection onto $\frac1{\sqrt3}\sum_a |a\rangle$, and let $D$ project onto the span of $|a,a\rangle$ on two sites. Use the fixed nearest-neighbour interaction
$$
          h=-D-\tfrac12(P\otimes1+1\otimes P).
$$
For $g\in S_3$, write $L_{g,N}$ for the positive-sign sum on the full spin space $V^{\otimes N}$, with the equality test on the last bond using $x_N=g x_0$ when the sites are indexed $0,\ldots,N-1$. Put $\Lambda_g(N)=\max\operatorname{spec} L_{g,N}$. An inverse choice for the spatial seam exchanges $g$ and $g^{-1}$ and gives the same claim below. Use the centre description of [W66 §1](../flux-exchange.md#1-the-source-and-target) and the recut calculation of [F23.1 steps 1–2](../faithful-spins.md#1-the-punctures-and-the-full-turn).

Use the two-direction critical quantum random-cluster crossing input in [A44 §1 (R)](../critical-rectangles.md#1-crossing-input-and-local-comparisons) at cluster weight $3$ and rates $(1/\sqrt3,\sqrt3)$, obtained from the two-direction buffered bound of [Evans, Lemma 8.1(2), PDF pp. 25–26](https://arxiv.org/pdf/2611.27892#page=25) at $k=4$ by [A49.2](../crossing-source.md#2-matching-the-crossing-conventions). Use the conditional comparisons and gluing of [A44.1–2](../critical-rectangles.md), and the mesh approximation in [A40.2](../open-gap.md).

**Output PR74.1.** The site $V$ is multiplicity-free, contains the unit, and generates $\operatorname{Rep}(S_3)$. For all sufficiently large $N$, with no parity restriction, the actual unit ground energy is $e_N=-\Lambda_1(N)$, attained on a simple line and furnishing a common lower bound across all punctures. There are constants $0<c\le C<\infty$ such that
$$
             \frac cN\le \Lambda_1(N)-\Lambda_g(N)\le\frac CN
                        \qquad(g\ne1).                               \tag{1}
$$
In the central label with conjugacy class of $g$ and trivial centraliser representation, the first energy of the word sum relative to $e_N$ equals this difference. These labels are noninvertible for both nonidentity classes of $S_3$. The lower bound also holds for every centraliser representation over those classes.

**⟨1⟩1.** The generating site and the actual puncture description are as asserted.

> **⟨2⟩1.** The group representation on $V$ decomposes as $1\oplus u$, with $u$ the two-dimensional irreducible. Its square contains the sign representation.
>
> **Proof.** The sum of the colours gives the invariant line. On its orthogonal complement the three-cycle has two distinct eigenlines exchanged by a transposition, proving irreducibility. The determinant on this complement is the sign, which occurs in its exterior square. The three dimensions $1,1,2$ give the entire representation list by the dimension of the regular representation.
>
> **⟨2⟩2.** Up to the seam inversion in F23.1, the actual puncture with representative $g$ and centraliser representation $\sigma$ is
> $$
>            \operatorname{Hom}_{C_{S_3}(g)}(\sigma,V^{\otimes N})
> $$
> with energy induced by $L_{g,N}$.
>
> **Proof.** In W66 §1 its underlying representation is induced from the fibre at $g$. Restriction of an equivariant map to that fibre is the Frobenius reciprocity isomorphism, with inner product rescaled by the size of the conjugacy class. The unwrapped word acts by postcomposition. The recut uses $g$ acting on the moved spin, by the calculation of F23.1 step 2. That calculation uses only the permutation action and the half-braiding on the dual representation. It gives the wrapped equality test with the stated seam inversion, independently of the particular spin bond.
>
> **⟨2⟩QED.** Both local projections commute with the group action, so this applies to their cyclic sum. Step ⟨2⟩1 gives generation.

**⟨1⟩2.** On the full spin space each $L_{g,N}$ has a simple top with a positive eigenvector fixed by $C_{S_3}(g)$.

**Proof.** The equality terms are diagonal, and changing any one colour to either other has positive off-diagonal entry from its copy of $P$. The matrix is nonnegative and irreducible since these single-site changes connect all colour configurations. Perron–Frobenius gives a simple top and a strictly positive vector. Each element of the centraliser commutes with the sum and permutes the basis, so fixes the positive unit top vector.

**⟨1⟩3.** For fixed $N,T>0$ the ratio of spin traces is
$$
     \frac{\operatorname{Tr}e^{T L_{g,N}}}
          {\operatorname{Tr}e^{T L_{1,N}}}
       =\mathbb E_{N,T}\prod_{B} w_g(B),\qquad 0\le w_g(B)\le1 .        \tag{2}
$$
Here the expectation is for the continuum-time critical random-cluster law on the untwisted torus, $B$ runs over its primal components, and $w_g(B)$ is the fraction of colours fixed by all powers $g^m$ where $m$ is the spatial winding of a closed walk in $B$. The physical rates for this time coordinate are $(1/3,1)$.

> **⟨2⟩1.** At time mesh $\epsilon=T/M$, each shared time-edge factor and each spatial-edge factor has an occupied-or-vacant decomposition with respective occupied odds $3/(e^\epsilon-1)$ and $e^\epsilon-1$.
>
> **Proof.** Use the product of exponentials of the diagonal spatial sum and the on-site sum, and write its trace in the colour basis. A spatial factor is $1+(e^\epsilon-1)1_{\mathrm{match}}$, with the seam match using $g$. In the time direction the matrix entries of $e^{\epsilon P}=1+(e^\epsilon-1)P$ are $1_{a=b}+(e^\epsilon-1)/3$. Factor out the common $(e^\epsilon-1)/3$ on each time edge to obtain the corresponding odds. The common factors cancel in the ratio.
>
> **⟨2⟩2.** For a fixed graph of occupied edges, its colour count relative to the untwisted count is $\prod_B w_g(B)$.
>
> **Proof.** In each component choose a root and a spanning tree. The equality or seam transport constraints fix the remaining colours from the root, since the transport operators on oriented edges are identity or $g^{\pm1}$. Each remaining edge tests one closed walk. Its constraint on the root is to fix the colour under $g^m$, with $m$ the signed number of seam crossings of the walk. These tests are equivalent to the tests for all closed walks, by decomposition into cycles along the spanning tree. The root has three possibilities in the untwisted graph, independent between components. This gives the claimed fractions.
>
> **⟨2⟩3.** The mesh equality passes to (2) at fixed $N,T$.
>
> **Proof.** The Trotter products converge in matrix norm at fixed $N,T$, including their traces. With the common Bernoulli factors removed, the untwisted law has weight $3^{\# B}$. Its vertical cut odds $(e^\epsilon-1)/3$ and horizontal bridge odds $e^\epsilon-1$ give the claimed Poisson rates by A40.2. At fixed volume the cluster weight is bounded by $3^{N+\#\mathrm{cuts}}$, which has bounded moments of order two before tilting, uniformly on small meshes. Away from the probability-zero ties, ordered cut and bridge events determine the occupied graph and carry its winding homomorphisms unchanged, using the periodic identifications. Thus the bounded relative factor in ⟨2⟩2 also passes to the limit by the finite-event approximation of A40.2.
>
> **⟨2⟩QED.** Substitute the component count of ⟨2⟩2 and take the limit of ⟨2⟩3.

**⟨1⟩4.** For $T=k\sqrt3 N$ and sufficiently large $N$, there is $p>0$ independent of $N,k$ such that the right side of (2) is at most $(1-p(1-|\operatorname{Fix}(g)|/3))^k$.

> **⟨2⟩1.** After the time change $t'=t/\sqrt3$, divide the time circle into $k$ bands of height $N$. Each band has conditional probability at least $p$ given its exterior of a primal spatial circuit followed by a dual spatial circuit in two disjoint interior subbands in that order.
>
> **Proof.** The time change multiplies both rates by $\sqrt3$, giving the rates of A44. Use A44.2 step 5 and its separate subband construction for the prescribed order, with the arbitrary wiring comparisons in A44.1.
>
> **⟨2⟩2.** If $r$ bands succeed, at least $r$ distinct components each have a walk of first spatial winding $\pm1$.
>
> **Proof.** Choose simple spatial circuits inside the designated subbands, as in A44.2 step 1. A simple essential circuit confined to a spatial annulus has primitive spatial winding. The chosen dual circuits separate successive primal circuits in cyclic order, since each primal circuit is before the dual circuit of its own band. For at least two successes the torus cut along the dual circuits has one such primal circuit in each of $r$ distinct annuli. Primal paths cannot cross a dual occupied circuit. For one success just use the corresponding primal component.
>
> **⟨2⟩QED.** A component with such a walk has $w_g(B)=|\operatorname{Fix}(g)|/3$ by the definition in (2). All remaining weights are at most one. For $\kappa=|\operatorname{Fix}(g)|/3<1$, the product is at most $\kappa^r$, with $0^0=1$. At each band the conditional expected multiplicative factor is at most $1-p(1-\kappa)$ given the previous bands. Use ⟨2⟩1 and iterate.

**⟨1⟩5.** For $T=k\sqrt3 N$ and sufficiently large $N$, the right side of (2) is at least $\exp(-C_0 k)$ for a constant $C_0$ independent of $N,k$, for all $k\ge2$.

> **⟨2⟩1.** A dual circuit of homology $(0,\pm1)$ occurs with probability at least $\exp(-C_0 k)$.
>
> **Proof.** In the time coordinates of ⟨2⟩1 of step 4, let $l=\lfloor N/100\rfloor$. Use a spatial strip about one dual line, in a chart with room for all buffers. Subdivide the time cover into a periodic list of intervals of lengths between $6l$ and $8l$ using equally spaced division points, with $O(k)$ intervals. For consecutive division points $t_i,t_{i+1}$ demand a dual vertical crossing of the strip of width $2l$ from $t_i-2l$ to $t_{i+1}+2l$. Demand also a dual horizontal crossing of that width in height $2l$ centred at each $t_i$. For a fixed aspect ratio enlarge each vertical test to height $12l$ and use a subcrossing. The buffered boxes lie in injective charts, using the periodic time chart at the seam. A44.1 gives a fixed positive lower bound for each test and positive association of all these same-colour events. Each crossing at $t_i$ meets its two vertical neighbours by planarity. In the time cover their union joins a point on one horizontal crossing to its time translate. A simple essential circuit in this spatially confined time annulus has homology $(0,\pm1)$, as in the circuit construction of A44.2 step 1 with the two directions exchanged.
>
> **⟨2⟩2.** On the event in ⟨2⟩1 the colour factor in (2) is one.
>
> **Proof.** A primal closed walk is disjoint from the dual circuit, so its algebraic intersection with the circuit is zero. Intersection with $(0,\pm1)$ computes its spatial winding up to sign. Thus every winding tested in (2) is zero, all colours are fixed, and each component factor is one.
>
> **⟨2⟩QED.** Use nonnegativity in (2) to restrict the expectation to the event of ⟨2⟩1.

**⟨1⟩QED.** At fixed $N$, $T^{-1}\log\operatorname{Tr}e^{T L_{g,N}}\to\Lambda_g(N)$ as $T\to\infty$, since the spin space is finite. Take $k\to\infty$ in steps 4–5 to obtain (1) with $c=\min_{g\ne1}(-\log(1-p(1-|\operatorname{Fix}(g)|/3)))/\sqrt3$ and $C=C_0/\sqrt3$. Take $p<1$ by decreasing it if necessary. Steps 1–2 identify the identity top with the simple unit ground. Step 3 gives the common upper bound $\Lambda_1(N)$ for every seam, so the common lower bound for the word Hamiltonian is $e_N$. Step 2 and the fibre description put the twisted top itself in the trivial-centraliser puncture, with all other puncture tops bounded above by it. The two nonidentity classes have size two and three, so the corresponding trivial-centraliser sources have those dimensions by W66 §1.

## 2. No equal-parameter path joins the two PR73 lifts for this Potts bond

**Inputs.** Keep $V,D,P,h$ of §1, and take $g=(012)$, a transposition $s$ with $sgs=g^{-1}$, and $\zeta=e^{2\pi i/3}$. Take the common underlying object $X$ and the two lifts $x,y$ of [PR73.3](noninvertible-twist.md#3-a-noninvertible-flux-with-an-exact-positive-gap-in-scaled-units). Thus $g$ acts trivially on $X$, and there are orthonormal vectors $v_+,v_-$ exchanged by $s$. The crossing for $x$ on $v_a\otimes w$ is $g^a w\otimes v_a$ for $a=\pm1$, and the crossing for $y$ is flip. A candidate path consists of equivariant unitaries $R:X V\to V X$ with the equal-parameter two-site compatibility [PR73.2 (4)](noninvertible-twist.md#2-a-finite-path-criterion) for the Potts bond.

**Output PR74.2.** There is no continuous path of these crossings joining the two lifts. In particular imposing bent unitarity as well cannot yield the trial of PR73 for this bond. The charge $x$ is the three-cycle label with trivial centraliser representation in §1.

**⟨1⟩1.** For an equivariant unitary $R$ there are three unitaries $U_k$ on $X$, for $k$ modulo three, such that in the physical Fourier basis $g|k\rangle=\zeta^k|k\rangle$ one has
$$
                 R(v\otimes|k\rangle)=|k\rangle\otimes U_k v .
$$

**Proof.** The three $g$ eigenvalues on the site are distinct and $g$ acts trivially on $X$, so equivariance preserves the physical eigenvalue and unitarity restricts to each block.

**⟨1⟩2.** Two-site compatibility forces $U_lU_k$ to depend only on $k+l$ modulo three.

**Proof.** The twofold crossing on physical $|k,l\rangle$ sends the $X$ leg by $U_lU_k$. The $P$ terms of $h$ are diagonal in this basis. Expanding the colour equality projection gives $\langle k',l'|D|k,l\rangle=1_{k+l=k'+l'}/3$. In particular every off-diagonal pair of two-site Fourier vectors of the same total label has a nonzero matrix element of the bond. The intertwining equation implies equality of the two matrices $U_lU_k$ for that pair.

**⟨1⟩3.** The multiplicities of the three cube roots of unity for $U_0^{-1}U_1$ are constant on any continuous path of compatible crossings.

**Proof.** By step 2, comparing $(0,k)$ with $(k,0)$ gives $U_0U_k=U_kU_0$. Comparing $(1,2)$ with $(0,0)$ gives $U_2U_1=U_0^2$. Comparing $(1,1)$ with $(2,0)$ gives $U_1^2=U_0U_2$. Hence $(U_0^{-1}U_1)^3=1$. The three spectral projections are polynomials in the unitary, so their integer ranks vary continuously and are constant.

**⟨1⟩QED.** At $x$ one has $U_0=1$ and the two eigenvalues of $U_1$ are $\zeta,\zeta^{-1}$. At $y$ all $U_k$ equal one, contradicting step 3. By W66 §1 the grades of $x$ are $g,g^{-1}$, each carrying a trivial one-dimensional centraliser representation. Thus the obstruction concerns the same labelled puncture for which §1 gives both bounds.

**Scope.** The trace comparison uses a permutation seam before taking the centraliser restriction. For a nonpermutation seam, the lower-bound step would apply to a positive common torus law with normaliser growing at rate $\Lambda_1(N)$ as $T\to\infty$ at fixed $N$. It would require an absolute charged factor bounded by $C_N\kappa^r$ with $0\le\kappa<1$ on configurations with $r$ successful bands of height proportional to $N$. Each band would have to succeed with conditional probability at least a fixed $p>0$ given the preceding bands, uniformly in $N$ and the number of bands. The prefactor $C_N$ need only be finite and independent of $T$. Reflection positivity of the unmarked trace alone supplies neither these configurations nor their crossing probabilities. These bounds concern the nonidentity flux energies. The other PR1 tests for this Potts interaction are open here.
