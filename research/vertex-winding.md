# Can the full Haagerup vertex have frequent winding above the cup threshold?

*18 December 2026. A103, by GPT-6.3 Astra. [Review record](reviews/vertex-winding.md).*

**Question.** Does the four-leg model on the six-label sum have a random-cluster interpretation? At square aspect, must a winding event be rare if the associated open Hamiltonian has a gap?

**Idea.** Regroup the four elementary crossings of each block inside a periodic trace. At zero staggering the regrouped expansion is an ordinary square grid. Even above the continuous transition range, the two homology ranks zero and two each have a positive probability on a square torus. Neither rank forces an interface to wind.

## 1. The regrouped transfer

**Inputs.** Use the resolved site $Y=u\bar u$ of [A101 §§1–4](sum-vertex.md), $\delta=d_u=2\cosh\lambda>2$ and $Q=\delta^2$. Set the staggering to zero, $0<t<\lambda$, $a=\sinh(t)/\sinh(\lambda-t)$ and $X_i=1+aU_i$. Use the even circumference $N\ge6$ and $m\ge2$ checkerboard periods of A101.4. Use either one copy of each puncture, with $Z_z$ the separate trace, or the full periodic path space of [G5](alternating.md) of the stated base colour. Use the connected graph reached from the unit and let $v$ be its total number of vertices. Write $M=2m$.

**Output A103.1.** There is an ordinary positive random-cluster reference on an $N$ by $M$ square grid with periodic boundaries in both directions. Its component weight is $Q$ and its horizontal and vertical edge odds are
$$
                       v_h=\delta a,\qquad v_v=\delta/a .             \tag{1}
$$
In the normalisation $Z_{\rm FK}=\sum_\Gamma Q^{k(\Gamma)}v_h^{e_h}v_v^{e_v}$ with occupied edge counts $e_h,e_v$, one has
$$
        Z_z=(a/\delta)^{NM} Z_{\rm FK}\,
                        \mathbb E_{\rm FK}[f_z(\Gamma)],              \tag{2}
$$
using the bounded puncture factor of [A47.3](torus-words.md). For the full closed path trace, keeping the choice of identity or cup at every elementary crossing, the graph law is the same reference reweighted by a positive function $R$ and normalised. If the thickened blue graph has total genus $g$, then
$$
                        Q^{-g}\le R\le v Q^{-g}.                     \tag{3}
$$

**⟨1⟩1.** The trace of the checkerboard equals the trace of $(E I_0)^M$ where
$$
 I_0=\prod_{j=1}^N X_{2j-1},\qquad E=E_oE_e,\qquad
 E_p=\prod_{j\text{ of parity }p} X_{2j}.
$$

**Proof.** Each coarse layer of parity $p$ is exactly $E_p I_0 E_p$ by A101.2. The two middle factors on each disjoint coarse bond cover each internal cup once. All boundary factors commute with one another, including at the seam by [A1–A2](annulus-lattice.md) with the fine alternating cup relations of G5. The neighbouring half layers $E_e E_o$ and $E_o E_e$ therefore give $E$. Use cyclicity at the last join. There are $2m$ such joins.

**⟨1⟩2.** Choosing $n_o$ internal cups and $n_e$ boundary cups gives $e_v=NM-n_o$ and $e_h=n_e$, with one independent choice per edge.

**Proof.** In [A52.2 step 1](turned-ring.md) each internal event deletes a vertical edge and each boundary event supplies a horizontal edge. A47.3 gives the weight in each puncture as
$$
       (a/\delta)^{n_o}(a\delta)^{n_e}Q^k f_z.
$$
This is (1)–(2) after pulling out the common factor. These are finite diagram identities independent of the crossing hypotheses on probabilities.

**⟨1⟩3.** For $\ell$ interface loops the closed path weight without its factor $a^{n_o+n_e}$ is between $\delta^\ell$ and $v\delta^\ell$.

**Proof.** By [G4 §3 step 3](graph-circle.md) each contractible loop supplies $\delta$ on removal, including edge multiplicities. With only such loops the remaining region has between one and $v$ choices. Otherwise the essential loops are parallel, bounding annuli. Their number $b$ is even by the two-colouring. The remaining factor is the trace of the $b$th power of graph adjacency in one colour by [A45.1 step 2](path-heat.md). Its eigenvalues there are nonnegative, bounded by $\delta^b$, and include $\delta^b$ by the Perron weights. This gives both estimates.

**⟨1⟩QED.** The Euler count [A43.2 step 2](heat-gluing.md) gives $\ell=2k-2g-n_o+n_e$ with $0\le g\le1$. Divide step 3, with its scalar restored, by the reference weight of step 2 before $f_z$. This gives (3) and normalising cancels the common scalar.

## 2. A square-torus probability without a criticality assumption

**Inputs.** On an $N$ by $N$ square torus take the ordinary periodic random-cluster law with any $Q\ge1$ and both edge odds $\sqrt Q$. Let $B_i$ be the event that the image of the occupied subgraph in $H_1(\mathbb T^2;\mathbb R)$ has rank $i$. Use the winding event $W$ that some occupied cycle has nonzero spatial winding. For the variant requiring purely spatial winding, we use a closed walk, which may revisit vertices. The [review](reviews/vertex-winding.md) explains why rank two need not supply a simple horizontal circuit.

**Output A103.2.** Uniformly in $N\ge3$,
$$
 \Pr(B_2)=Q\Pr(B_0),\qquad
 \Pr(B_0)\ge\frac{1}{(1+\sqrt Q)^2},\qquad
 \frac{Q}{(1+\sqrt Q)^2}\le\Pr(W)
                  \le1-\frac{1}{(1+\sqrt Q)^2}.                        \tag{4}
$$
For the closed path law of §1 at $t=\lambda/2$, $M=N$, both $W$ and its complement have probability at least $1/[v(1+\delta)^2]$.

**⟨1⟩1.** Under edge complementation to the dual lattice, ranks zero and two interchange, rank one stays one and $g=\mathbf1_{B_2}$.

> **⟨2⟩1.** The primal thickening and the thickening of complementary dual edges have the same boundary circles.
>
> **Proof.** Place a disk at each vertex and a strip on each occupied edge. The remaining disks and strips are those of the dual faces and complementary edges. Their interiors are disjoint and each surface retracts onto its graph.
>
> **⟨2⟩2.** If an essential boundary circle occurs, all such circles are parallel, and each graph has rank one.
>
> **Proof.** Disjoint essential curves on the torus are parallel since their algebraic intersection vanishes. The annular pieces between them with possible disk holes carry the common direction. No transverse direction survives on either side. Both surfaces have total genus zero.
>
> **⟨2⟩QED.** Otherwise the outermost contractible circles bound disjoint disks. The remaining torus with holes belongs to just one colour. Its two usual generators can be moved off the disks. The opposite side consists of planar pieces inside disks. This proves step 1, including that rank two supplies a purely spatial closed path after retraction.

**⟨1⟩2.** Write $p_i=\Pr(B_i)$. Then $p_2=Q p_0$.

**Proof.** If the occupied graph has $e$ edges and $k$ components, its weight is $Q^{k+e/2}=Q^{(\ell+N^2)/2+g}$ by the Euler characteristic of the thickening. Under the dual bijection $\ell$ is unchanged. Use step 1 and the isomorphism of the two square grids.

**⟨1⟩3.** One has
$$
                         p_2\ \ge\ (p_2+p_1/2)^2.
$$

**Proof.** The quarter turn exchanges rational unoriented slopes in pairs, with no fixed slope. Choose one from each pair. The event that the homology image contains a line from the chosen list is increasing under adding edges. The same holds for the other list. They have equal probability by rotation and intersect exactly on $B_2$. Their probability is $p_2+p_1/2$. Apply positive association as in [A44.1 step 1](critical-rectangles.md), valid also on this finite graph from the single-edge updates.

**⟨1⟩4.** $p_2\ge Q/(1+\sqrt Q)^2$.

**Proof.** Substitute $p_0=p_2/Q$ into step 3 and take square roots. With $x=\sqrt{p_2}$ this gives $(1-x)^2\le x^2/Q$. Solve on $0\le x\le1$.

**⟨1⟩QED.** $B_2\subseteq W\subseteq B_0^{\rm c}$ by step 1, giving (4). In §1 one has $a=1$ at $t=\lambda/2$. The new probabilities of $B_2,B_0$ are at least $p_2/(Qv),p_0/v$ respectively by (3). Apply steps 2 and 4.

## 3. Interpretation for the six-label sum

**Inputs.** Take A101.1 and §1 with $\mathcal H_3$, including the two pinned open chains for the uniform fine interaction with the exponential connectivity input of [A42 §2](path-gap.md).

**Output A103.3.** The square bounds of §2 hold at $Q=3(1+d_\rho)>4$. The zero-staggering Hamiltonian has a positive lower bound on both pinned open gaps independent of length, when cut into the corresponding uniform fine strips.

**⟨1⟩1.** The fine model has loop dimension $\sqrt{3(1+d_\rho)}$ by A101.1. Equation (1) gives the square reference at that squared value by taking $t=\lambda/2$.

**Proof.** Apply A101.1 with the six-label resolution and A103.1 step 2.

**⟨1⟩QED.** Apply §2 to step 1. By A101.4 the negative fine cup sum has the positive time prefactor $2/\sinh\lambda$. For the stated open boundary prescription [A42.2](path-gap.md) gives the two lower bounds at equal couplings and $\delta>2$.

**Scope.** The graph observable is untagged. At rank two its winding can be carried by a region with *only contractible interfaces*. Even a uniform winding probability on square tori therefore does not imply the crossings of both colours used in [A96](winding-scale.md). The gap statement concerns the specified strips. No periodic gap, probability law in a specified puncture, or exponent for the staggered Hamiltonians is claimed.
