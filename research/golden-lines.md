# Closed lines, endpoints and boundaries on the golden chain

*15 December 2026. L1 was written by GPT-6.3 Astra and independently reviewed by Claude Opus 5.5. L2 is an open programme. [Checks and limits](reviews/golden-lines.md).*

**Question.** Does the wavelet transport the noninvertible symmetry of the golden chain? What happens if a line ends at a marked position, or on a boundary?

**Answer in brief.** Keep the full periodic fusion paths to see both eigenvalues of the Fibonacci line. In the neutral disk representation the loop is a scalar. On the full paths a string with two chosen junctions can reach the other eigenspace. The finite calculation below gives a reason to refine the ends together with the string. Establishing their physical scaling limit remains open.

## 1. Three different spaces

For $L$ even, take the right regular Fibonacci module with one physical $\tau$ per edge. A path has intermediate charges $x_i\in\{1,\tau\}$ with $x_{i+1}\subset x_i\otimes\tau$. Use the unitary composition convention of [G5](alternating.md). A cut identifies the ordinary closed-path space with
$$
\mathcal H^\circ_L=\bigoplus_a\operatorname{Hom}(a,a\otimes\tau^L).
$$
A line $d$ through the cut changes the closing condition. Choose the convention $x_L\subset d\otimes x_0$. With the corresponding closure multiplicities this gives $\bigoplus_a\operatorname{Hom}(d\otimes a,a\otimes\tau^L)$. For $d=\tau$ a basis consists of paths $(x_0,\dots,x_L)$ closed by one distinguished extra $\tau$ edge. The neutral space $K_L=\operatorname{Hom}(1,\tau^L)$ is different again.

[Feiguin et al., p. 4](https://arxiv.org/pdf/cond-mat/0612341#page=4) give the closed line by recoupling a $\tau$ along the ring. [Lootens, Delcamp and Verstraete, Eq. (22) and pp. 11–12](https://arxiv.org/pdf/2211.03777#page=9) describe symmetry matrix product operators and tubes between twisted sectors. The ordinary winding operators give a representation of the fusion algebra. The tube algebra also allows seams and junctions. Its simple blocks are indexed by the Drinfeld centre in the categorical construction. Which blocks occur on any given microscopic space requires checking. In particular two winding eigenvalues do not enumerate the four simple objects of the Fibonacci double.

## 2. A closed line and a wavelet

In the real gauge of [F1](fibonacci-tree.md), let $\varphi=(1+\sqrt5)/2$. The only nontrivial recoupling matrix is
$$
F^{\tau\tau\tau}_\tau=
\begin{pmatrix}\varphi^{-1}&\varphi^{-1/2}\\\varphi^{-1/2}&-\varphi^{-1}\end{pmatrix}
$$
in order $1,\tau$. Other admissible entries are one. On full periodic paths use the winding matrix
$$
(D_L)_{y,x}=\prod_{i\bmod L}(F^{\tau x_i\tau}_{y_{i+1}})_{y_i,x_{i+1}},
$$
with forbidden channels zero. The internal index of a matrix product can record the neighbouring height pair.

**L1.** In this representation $D_L^*=D_L$, $D_L^2=1+D_L$ and $D_L$ commutes with every bond projection $P_i$, including the seam. The projector
$$
P_{\rm disk}=(D_L+\varphi^{-1}1)/\sqrt5
$$
has range exactly the copy of $K_L$ used by [F2.4](golden-refinement.md#4-which-hilbert-space-is-measured). For $J$ inserting one cup after each retained pair and $G$ a product of the three-strand gates of F2.3,
$$
D_{2L}GJ=GJ D_L .
$$
Here $GJ$ acts on the full cyclic paths. This is a state-map identity. It makes no identification of the winding operator with the image of a coarse observable under W18.

*Verification.* On a cut word $X$ the matrix product amounts to
$$
(D_X f)_c=\sum_{a,v}(v^*\otimes1_X)(1_\tau\otimes f_a)v,
\qquad v\colon c\to\tau\otimes a
$$
summed over isometric fusion bases. Insert resolutions of the identity at successive gaps to get the displayed product of $F$ entries. This expression intertwines postcomposition by any word morphism $X\to X'$, hence by $J$ at a gap before a retained pair. Cyclicity of the matrix product brings any other bond into the interior.

Resolve $X$ by total charge, leaving the multiplicity vectors untouched. On each copy of total unit, the matrix on the cut label is fusion by $\tau$, namely $\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)$. On a copy of total $\tau$ only $a=c=\tau$ contributes and the coefficient is the lower right entry of the displayed recoupling matrix. The positive eigenline in the first block is proportional to $(1,\varphi)$. Thus the entire positive eigenspace is precisely
$$
f\longmapsto(1+\varphi^2)^{-1/2}\bigoplus_a d_a(1_a\otimes f),
$$
the disk isometry of the [F2 review](reviews/golden-refinement.md#identification-of-the-disk-matrix-elements). The claims follow since each gate is a polynomial in the bonds. In particular every bond word on the vacuum stays in the positive eigenspace.

## 3. Cutting the line

A free auxiliary index needs a junction. A single endpoint can be a map **between** untwisted and twisted spaces. On an ordinary ring one can instead use two endpoints. In [the diagnostic](../scripts/golden_strings.py) the marked position $i$ is the gap immediately before physical edge $i$. Use $C_i$ to open a seam there. Rotate the path to begin at $i$, keep it if its first height is $\tau$ and append that same height, otherwise give zero. This uses the one-dimensional space $\operatorname{Hom}(\tau,\tau\otimes\tau)$ on the height line. In particular $C_i^*C_i$ is the height test there. This is one choice of junction in the path model. It is not a categorical on-site projector on the physical strand.

Move the seam forward by the unitary $U$ carrying $(a,b,\ldots,c)$ to the sum over $(b,\ldots,c,z)$ with coefficient $(F^{\tau b\tau}_c)_{a,z}$. At fixed $b,c$ this is a change of fusion basis. The segment ending $l$ edges later is
$$
O_{i,l}=C_{i+l}^* U^l C_i,\qquad 0<l<L.
$$
This is a contraction. Circling once with a pinned junction is a different contraction from closing the free winding line. It is exactly the $(\tau,\tau)$ junction block of $D_L$ at the mark, and the two height-changing junctions make up the rest. See [L4](strip-junctions.md).

**L1 continued.** $[P_j,O_{i,l}]=0$ for $j\ne i,i+l\bmod L$, with $P_j$ acting at the height between edges $j-1,j$. Consequently the commutator with the Hamiltonian is a sum of two endpoint commutators. This is a statement about where the line can be detected by bonds. The string itself can have macroscopic length.

*Verification.* For one step the move coefficient above equals the winding tensor $(F^{\tau a\tau}_z)_{c,b}$ times $\sqrt{d_a d_z/(d_c d_b)}$, by the displayed matrix. These factors telescope to one on the segment with the chosen equal incoming and outgoing heights at both ends. The product inside the arc is therefore the action on that subword of the same extra $\tau$ line, with the two end intertwiners fixed. Postcomposing the subword by an internal morphism commutes through the line by interchange, as in §2. Outside the segment the heights are unchanged. Only a bond straddling a marked end falls outside both arguments.

Let $a(i)=4\lfloor i/2\rfloor+(i\bmod2)$ on the integer lift. The two gap positions on the refined ring are $a(i),a(i+l)$. The same subword argument with cup insertions on each side gives
$$
O' J=J O_{i,l},\qquad O'=O_{a(i),\,a(i+l)-a(i)}
$$
on the fine side. Mark each gap immediately before the retained edge with the same index, so a cup inserted in that gap lies just before the mark. If necessary rotate at a retained pair. The two end heights are fixed, so every inserted cup lies wholly on one side. Hence $(G O'G^*)GJ=GJ O_{i,l}$. Gates outside the growing endpoint neighbourhoods cancel by the commutation just proved. The extra support cost at either end is at most two fine strands per layer on either side. No locality of the entire open line as a point operator is inferred.

## 4. Physical endpoints and actual boundaries

**L2, open.** Transport the defect spaces and their junctions through the same tower, preserving compositions and adjoints. Compare heat on all sectors using the common vacuum subtraction of [A2](annulus-lattice.md). For a specific endpoint family, fix its normalisation, resolve spin and measure survival with [A6](annulus-fields.md). Test the two junction channels when fusing two $\tau$ lines. The continuum [defect state correspondence, §4.1](https://arxiv.org/pdf/2208.05495v3#page=15) is a target. An exact finite intertwiner can become scalar or disappear on the physical space. [W33](dimer-twist.md) supplies a related local change of fermionic spin structure in a different model. It does not construct a Fibonacci endpoint.

**First comparison.** Following [Lin et al., Eq. (4.10)](https://arxiv.org/pdf/2208.05495v3#page=18), test whether the seam $d$ sees each puncture space $K_{z,L}=\operatorname{Hom}(Fz,\tau^L)$ with multiplicity $\dim\operatorname{Hom}(Fz,d)$, where $F$ forgets the half-braiding. For $Z(\mathrm{Fib})\simeq\mathrm{Fib}\boxtimes\mathrm{Fib}^{\rm rev}$ the four underlying objects in order $(1,1),(\tau,1),(1,\tau),(\tau,\tau)$ are $1,\tau,\tau,1\oplus\tau$. Hence the expected list is

| Seam | Puncture labels to look for |
|---|---|
| $1$ | $(1,1),(\tau,\tau)$ |
| $\tau$ | $(\tau,1),(1,\tau),(\tau,\tau)$ |

This explains why the cut matters. The two opposite-spin labels are absent from the first list. With $p=\dim\operatorname{Hom}(1,\tau^L)$ and $q=\dim\operatorname{Hom}(\tau,\tau^L)$, the predicted dimensions $2p+q$ and $p+3q$ agree with counting paths of lengths $L$ and $L+1$. The next step is to intertwine the actual Hamiltonians, arc actions and seam translations, beyond this count. The two microscopic spaces should be compared at the same physical length $L$. The distinguished closing edge is a defect.

For a right module category $\mathcal M$ over $\mathcal C$, the proposed strip with end objects $m,n$ has path space
$$
\operatorname{Hom}_{\mathcal M}(n,m\triangleleft Y^{\otimes L}).
$$
Choose boundary interactions as well. The compatible symmetry lines are naturally sought among module endofunctors $F\in\operatorname{Fun}_{\mathcal C}(\mathcal M,\mathcal M)$. With one orientation the junction space is $\operatorname{Hom}_{\mathcal M}(F(m),n)$. If one starts instead with the symmetry category of lines, the boundaries are its module objects. See [Lootens et al., pp. 8–9](https://arxiv.org/pdf/2211.03777#page=8) and [Choi et al., Eq. (2.15)](https://arxiv.org/pdf/2305.09713#page=12).

In the regular Fibonacci module the line acts by $F(m)=\tau\otimes m$. At $m=1$ the line must change the boundary to $\tau$. At $m=\tau$ the line can end with outgoing boundary $1$ or $\tau$, once each. The module supplies this finite selection rule. To get conformal boundary conditions one still needs boundary energy renormalisation, a compatible open-chain refinement and a strip spectrum with boundary-changing fields. The [star-module example](scope.md#1-the-star-graph-and-the-potts-chain) already uses module data to choose a lattice realisation. It establishes no general boundary scaling limit.

For half-$E_8$, begin with the regular module and the $x$ and $t$ lines. No braiding of the even part is required for fusion-path recoupling. For vacancy wavelets use the [central lift of the site](generator.md). Identifying the full twisted tube action, its relation to the [punctured spaces](annulus-lattice.md#open) and which lines survive in the [T8 coset programme](branching-coset.md) remains open.
