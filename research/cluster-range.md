# Seven consecutive sites suffice for the four-particle interaction

*15 December 2026. W51′. Proof by GPT-6.3 Astra, independently reviewed by Sol. See the [review](reviews/cluster-range.md).*

**Question.** How short can the fully occupied window in [W51](cluster-gap.md) be for half-$E_8$? Can the many-block gap estimate be used without putting large blocks into the physical Hamiltonian?

**Answer in brief.** Seven sites suffice. A projection penalising the complement of the four possible placements of one cluster in seven slots has the same long-word kernel and inherits a uniform positive gap. The reason is that the overlaps of the four embeddings are positive after fixing phases. A lower bound for their Gram matrix then follows from a sum of squared differences.

## 1. Statement

Use W51 with even $q$, a unit cluster $\beta\colon1\to B^q$ satisfying (1) there, and right cyclic bend $C_q$. Suppose $L_B\beta=\lambda\beta$, where $L_B=C_q^{-1}$ and $\lambda^q=1$. At every cut $0<t<q$, put $A=B^t$, $D=B^{q-t}$ and write
$$\beta=(1_A\otimes F_t)\bar R_A,\qquad F_t\colon\bar A\to D.$$
Assume $\max_t\|F_t\|^2=a<2/(q+1)$. Write $S_m$ for the join of the pattern ranges in W51 on $m$ letters, allowing also $m=2q-1$. Thus for $m=2q-1$ these are exactly the $q$ single-cluster positions, with all other legs free. Subobjects, meets and joins below can equivalently be tested on every $\operatorname{Hom}(Z,B^m)$ for simple $Z$.

**W51′.** The joint kernel of all translates inside $m\ge2q-1$ letters of $Q_{2q-1}=1-S_{2q-1}$ is $S_m$. On the cyclic neutral word of W51 the short translate sum has the same kernel and a positive gap uniform in sufficiently large word length. For $B=x$ and the W51 line in half-$E_8$, $q=4$ and the hypotheses hold. In particular a single fixed interaction on fully occupied seven-site windows supplies (G) of [W30](hopping-gap.md).

## 2. Positive overlaps

Let $v_i=1_{B^i}\otimes\beta\otimes1_{B^{m-q-i}}$, where $0\le i\le m-q$, and put $w_i=\lambda^iv_i$. For $0<t<q$ and admissible $i,i+t$,
$$0\le w_i^*w_{i+t}\le a\,1.$$
Indeed the middle factor of $v_i^*v_{i+t}$ is $(\beta^*\otimes1_A)(1_A\otimes\beta)$. Bending the first $t$ legs of $\beta$ by [A1](annulus-lattice.md) gives
$$(F_t\otimes1_A)R_A=L_A\beta=\lambda^t\beta.$$
Using this formula for the second cluster and the original one for the first, the rephased middle factor is
$$(\bar R_A^*\otimes1_A)(1_A\otimes F_t^*F_t\otimes1_A)(1_A\otimes R_A).$$
This is the transpose to $A$ of the positive endomorphism $F_t^*F_t$ on $\bar A$, via the standard duality. It is positive with the same norm, by the unitary dual functor in A1 §1. At $m=2q$ the remaining overlap is $w_0^*w_q=\beta\beta^*=:P$.

Take a column of vectors $x_i$ in the common multiplicity space of $B^{m-q}$. For a positive contraction bound $0\le D\le a$,
$$2\operatorname{Re}\langle x,Dy\rangle\ge-\tfrac a2\|x-y\|^2,$$
by expanding the sum and the difference. At $m=2q-1$ there are $q$ positions. At $m=2q$ there are $q+1$, and the tuples $(v,0,\ldots,0,-v)$ with $Pv=v$ are in the kernel of the column map $x\mapsto\sum_iw_ix_i$. On their orthogonal complement $Px_0=Px_q$ and the endpoint cross term is nonnegative. In either case, on the stated complement (the whole space in the first case), for $k=m-q+1$,
$$\left\|\sum_iw_ix_i\right\|^2\ge
\sum_i\|x_i\|^2-\frac a2\sum_{i<j}\|x_i-x_j\|^2
\ge(1-ka/2)\sum_i\|x_i\|^2.$$
Thus at length $2q-1$ the position subspaces are independent. At $2q$ the only relations are the common two-cluster range at the endpoints.

## 3. Longer windows and gap

We claim $S_m=(S_{m-1}\otimes B)\cap(B\otimes S_{m-1})$ for $m\ge2q$. For $m=2q$ the left window contains positions $0,\ldots,q-1$ and the right window $1,\ldots,q$. The relation just proved makes their intersection the sum of the interior positions and the common endpoint range. These are exactly the patterns of length $2q$.

For $m>2q$ choose $2q-1$ consecutive letters in the overlap of the two windows. Every pattern on either window forces the unique whole cluster of its phase there. The $q$ ranges on these common letters are independent even after tensoring by the other legs, by the same Gram bound. The two decompositions of any vector in the intersection must therefore agree phase by phase, labelling phases by cluster starts modulo $q$ on the entire string. Within a phase the two windows together force all the complete clusters in that string. Their projections commute because their positions are identical or disjoint. This gives exactly the full pattern and proves the claim. Induction now gives the open kernel, since the overlapping windows together contain all translates. Tensoring preserves the relevant meets and joins by finite-dimensional functional calculus.

For the long fixed $L$ of W51, let $c_L>0$ be the smallest positive eigenvalue of the sum of short translates inside $B^L$. This sum is at least $c_L Q_L$ by the open kernel. In the applications $Q_L\ne0$, and if $Q_L=0$ the inequality holds with arbitrary positive $c_L$. Summing around the ring by cyclic bends counts each short translate $L-2q+2$ times. Thus the short sum dominates $c_L/(L-2q+2)$ times the long one. The global cluster words are killed by each short translate by restriction to its pattern, so W51 gives the stated kernel and gap.

## 4. Half-$E_8$

The space of the two planar cup pairings is invariant under the bend, since rotation permutes the matchings up to the cup sign. Its one-dimensional orthogonal complement is therefore an eigenline. W51 §5 gives $\|F_t\|^2\le1/\min(d_x,d_y)<3/8<2/5$ for $t=1,2,3$. Thus the seven-site projector works. It is nonzero since the four independent ranges have total categorical dimension $4d_x^3<d_x^7$. At length six or less there is a placement with no complete four-particle cluster inside the window, imposing no constraint if the partial clusters have arbitrary free ends. This last observation concerns this particular free-end rule. It gives no lower bound for other Hamiltonians.

## Scope and diagnostics

The comparison gives no numerical value for $c_L$. The proof uses the spherical rotation and the categorical norm. No choice of braiding or explicit crossing matrix enters. No numerical estimate enters the gap proof.
