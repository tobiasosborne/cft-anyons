# How soon can a bounded detector see a puncture on a ring of unit copies?

*16 December 2026. L37, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/annular-depth.md).*

**Question.** The split in [HJ16](haagerup-return.md) drops out of all the indicated local thermal tests. Can a bounded experiment resolve it? How many disjoint nearest-neighbour gate layers must precede a readout on two adjacent blocks?

**Result under the inputs below.** On the idle inputs specified below, a puncture-dependent readout needs at least $\lceil N/2\rceil$ layers. With the travelling subobjects of §1, that depth suffices to read any effect in the complete multiplicity algebra, including within a single simple puncture. It uses a pair travelling in opposite directions. The readout is local at the end of the circuit. An effect that distinguishes input punctures or multiplicity states at fixed data has global support as an observable of the initial state.

## 1. Inputs and operations

Use [A1](annulus-lattice.md) on $N\ge4$ identical blocks. Fix a Hilbert space $D_0$ of data indices per block and an isometry of $D_0\otimes1$ into the block object $Y$. We use the subspaces
$$
          \mathcal I_z= V_z\otimes D_0^{\otimes N},\qquad
          V_z=\operatorname{Hom}(Fz,1)
$$
inside $\operatorname{Hom}(Fz,Y^{\otimes N})$ by postcomposition with the unit inclusions, with the source trace of L34. A comparison fixes the data state, including all its correlations, while changing $z$ or the multiplicity state. More generally the reduced density matrix of the data must be the same. Work only with nonempty $V_z$. The twist of each such $z$ is one by the full turn on a word of units.

A layer consists of arbitrary **common** unitary morphisms of one or two consecutive blocks on disjoint supports. A final effect is a common positive contraction on two adjacent blocks. Common means the same morphism, evaluated in each simple puncture by A1, including across the seam. There is no external readout of the source and no intermediate measurement or nonlocal classical communication. The upper bound uses extra orthogonal subobjects $D_0\otimes c$ and $D_0\otimes\bar c$ in $Y$, $c=\bigoplus_s s$. It suffices to add block capacity for these alternatives, with the same $D_0$ as on the idle input. For polynomially many copies on an L7 site this still takes $O(\log N)$ slots.

## 2. Lower bound including the last missing bond

Evolve the effect backwards. At the outset draw the measured edge. At each layer include only gates incident on the current support, enlarging the drawn interval by their edges. Other gates commute through and cancel. Disjoint supports commute by [A1](annulus-lattice.md) after cutting between them, including on the four-block ring. Until all sites have been reached, at most two new edges can be added in one layer. While two or more sites are missing these can only be the two boundary edges. With a single missing site they cannot both be used in a disjoint layer. Once all vertices have been reached a final missing edge may be added.

If $d<\lceil N/2\rceil$, there is still a missing **edge**. For even $N$ this follows from $1+2d<N$. For odd $N$ the only additional case is $1+2d=N$. Reaching all edges then requires two new edges in every layer. Just before the last layer the interval would have $N-2$ edges and $N-1$ sites, leaving only one exterior site. The required two gates share that site, a contradiction.

Cut the ring along a missing edge. Every surviving gate and the measured effect now act by postcomposition with morphisms in a linear word. This remains true if the word contains all the sites. Matrix entries of their product between any two unit-copy words are scalar morphisms $1\to1$. Cut changes on the inputs just rotate the data indices because all their objects are units. Consequently the compression is $1_{V_z}\otimes A$ with $A$ common to all $z$. No input comparison of §1 is distinguished. A bound based only on the number of sites in the backwards support would miss the last-edge argument.

## 3. Meeting at the opposite bond

In layer one create the weighted cup of [L34 (1)](annular-return.md) on two adjacent sites, leaving both data indices at their positions. The emission is an isometry between isomorphic subobjects and extends to a two-block unitary, for instance by interchanging its input and image. Order sites cyclically so the left site carries $\bar c$ and the right site carries $c$. Move $\bar c$ left and $c$ right through unit copies. Each move interchanges the appropriate subobjects by a unitary, leaving all data indices fixed. Use both disjoint moves when at least two untouched sites remain along the complementary arc between the particles and just one move for a single remaining site. This takes $\lceil(N-2)/2\rceil$ further layers. The final adjacent pair is in order $c,\bar c$.

For the amplitude cut **between** the two original sites after emission. The new arrow is $L_{\bar c}$ applied to the emitted vector. By [A1 items 3–4](annulus-lattice.md) this equals the inverse $L_c$ applied to that vector, since the total left turn is one on these inputs. The intervening unit sites can be suppressed throughout. All subsequent moves avoid this cut and are identities on the moving objects. Hence on the meeting bond the amplitude of $f\in V_z$ is exactly $J_z(f)$ of L34 (2) at $b=1$. In particular both particles together have supplied **one** winding.

Given effects $0\le M_z\le1$ on $V_z$, read (5) of L34 there, leaving data fixed and extending the effect by zero on the other subobjects. If $U_{\rm circ}$ denotes the circuit and $X(M)$ the readout, the initial-state observable
$$
             A(M)=U_{\rm circ}^* X(M) U_{\rm circ}
$$
reduces every $\mathcal I_z$ and restricts there to $M_z\otimes1$. Indeed the meeting configurations are invariant for the terminal matrices and their adjoints by L34 (6). The same construction on arbitrary complex matrices is a norm-preserving $*$-homomorphism into a corner, with equality of products before compression. The layer count is for measuring the effect. Applying an operator and then undoing the gates to return to the idle ring uses the inverse circuit as well.

**Limits.** The lower bound is for one local output. It does not bound the depth for a distributed observation followed by classical processing of all the results, or the real time of an interaction of unbounded strength. No assertion is made for different initial data, or initial states with non-unit objects on the blocks. [Finite checks](../tests/test_annular_depth.py) exhaust backwards supports on small odd and even rings.
