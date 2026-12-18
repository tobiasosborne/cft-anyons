# Independent review of A83

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Proposal by GPT-6.3 Astra. Reviewed [height-shielding.md](../height-shielding.md) at SHA-256 `6966482b45dd35e85dfacb8dd1a045b5de0974ac21d0f55146ec5a6debba27fc`.*

**Verdict.** A83.1 is accepted as stated. It is a finite statement about two face models on a path graph with $h\ge3$, common face weights and common pins on a planar patch, and arbitrary exterior weights. A83.2 is accepted as stated, conditional on the two-direction buffered crossing input (R) of A44 §1 in the time units of A44, which A49.2 supplies for $1<d<2$ under its external hypothesis. I looked for a counterexample in the sign clusters, in diagonal crossings of the extremal circuits, in the torus weights, in the nesting of labels and in the mesh treatment of the crossing bounds. None survived. No step fails. Two clarifications are recorded below and verified in Lamport form. Neither changes the statement.

## Findings by step, §1

- **⟨1⟩1 (sign constraint).** Equal parity at a vertex gives $|X_v-Y_v|\ge2$ at a disagreement. Along a side $(X_u-Y_u)-(X_v-Y_v)\in\{-2,0,2\}$, so adjacent disagreements cannot have opposite signs. At an agreement vertex $k$ both entries of a neighbouring pair are neighbours of $k$, so either order is valid. At two adjacent disagreements with a common sign the two possible orders are the original one and its simultaneous reversal, valid because $Y$ is valid. The ordered boundary data enter only as prescribed signs. Correct.
- **⟨1⟩2 ⟨2⟩1.** The disconnected subsets of the four-cycle $a,b,c,e$ are exactly $\{a,c\}$ and $\{b,e\}$. In every other case the disagreements on a face carry one sign, and since the other vertices agree, flipping them swaps the two copies on the whole face and leaves $w(X_f)w(Y_f)$ unchanged. Correct.
- **⟨1⟩2 ⟨2⟩2.** If $a,c$ disagree and $b,e$ agree with heights $k_b,k_e$, the two distinct heights at $a$ are common neighbours of $k_b$ and $k_e$. Two distinct path vertices have at most one common neighbour, so $k_b=k_e=k$ and the pairs are $\{k-1,k+1\}$, which also forces $2\le k\le h-1$. I recomputed both displayed pairs. For (1) the equal-sign value is $(1+\epsilon\psi_k/\psi_{k+1})(1+\epsilon\psi_k/\psi_{k-1})$ and the opposite-sign value is $1$. For the exchanged weight they are $(1+\epsilon\psi_{k+1}/\psi_k)(1+\epsilon\psi_{k-1}/\psi_k)$ and $\epsilon^2\psi_{k+1}\psi_{k-1}/\psi_k^2$. In both cases the first dominates the second, giving (3) with $c_0,c_1\ge0$. Correct.
- **⟨1⟩3 (sign clusters).** This is the Edwards–Sokal expansion of the ferromagnetic factors (3) together with the hard equalities on sides. Agreement vertices, including common pins, carry no sign and are not in any component. The exterior factor is constant because the ordered boundary and exterior are fixed. Conditional on the graph and the unordered data, components avoiding the boundary have independent fair signs. Correct.
- **⟨1⟩4 (blocking).** A positive vertex needs $X>Y\ge1$ of equal parity, so $X\ge3$. Vertices with $X=1$ and their side neighbours, which have $X=2$, are therefore excluded. Component edges are sides and the optional diagonals of faces with exactly two opposite disagreements. A side meets a diagonal only at an endpoint, and two diagonals meet only when they are the two diagonals of one face. So a component path crossing the low circuit either uses a circuit vertex or uses the other diagonal of a circuit face, whose endpoints are side neighbours of circuit vertices. Both are excluded. The high circuit blocks negative components symmetrically, with $h$ and $h-1$. Lemma R1 below writes out this crossing argument. Correct.
- **⟨1⟩QED (coupling).** Flipping all free components that meet $A$ is a measurable involution of the auxiliary graph, unordered data and signs, which preserves the joint law by ⟨1⟩3. Hence the flipped first sample $X'$ has law $\mu$ and $(X',Y)$ couples $\mu$ and $\nu$. On the event that no component meeting $A$ reaches the boundary, $X'_A=Y_A$ at agreements and at every disagreement of $A$. That event contains $\{X\in\mathcal B\}$ pointwise by ⟨1⟩4, and $X$ has law $\mu$. This gives (2). The flip rule depends only on the graph and the agreement set, not on $\mathcal B$. Correct.

## Findings by step, §2

- **⟨1⟩1 ⟨2⟩1 (torus label sum).** The chosen ε-term is the backtrack with the square-root bend weight, and the identity term carries weight one. Contractible interfaces each give $\sum_jM_{ij}\psi_j/\psi_i=d$, with the inner region label in the numerator, as one checks on $U^2=dU$ in the path representation. Essential interfaces have zero net turning and alternate colours, so $e$ is even, and the cyclic label sum is the trace of $M^e$ on the parity of one colour. That block of $M^e$ is positive semidefinite with Perron eigenvalue $d^e$, giving $d^e\le\cdot\le hd^e$. Without essential interfaces the remaining region has between one and $h$ labels of its parity. Correct.
- **⟨1⟩1 ⟨2⟩2.** The thickened blue graph has $Nm$ vertices and $Nm-n_o+n_e$ edges, so $\chi=n_o-n_e$. Its boundary circles are the interfaces and its total genus on the torus is at most one, giving $\ell=2k-2g-n_o+n_e$. Correct.
- **⟨1⟩1 ⟨2⟩QED.** The ε-terms are present horizontal bonds and absent vertical bonds, so the power is $\epsilon^{n_o+n_e}$. The ratio to $(\epsilon/d)^{n_o}(\epsilon d)^{n_e}(d^2)^k$ lies in $[d^{-2},h]$, and the normalised density is at most $hd^2$. These are exactly the grid weights of A53 §1 with $h=\epsilon$, so the comparison law is the blue random-cluster grid law whose mesh limit A53.1 step 1 identifies with the A44 law. Correct.
- **⟨1⟩2 (label chain).** Conditional on the bonds the labels form a tree-indexed Markov chain along the nesting of contractible interface disks, with kernel (5). I checked the lower bound. For $h'\in\{h,h+1\}$ with $k-h'$ even, $(P^k)_{ij}=\sum_l(P^{k-h'})_{il}(P^{h'})_{lj}$ where every $l$ with positive weight has the parity of $i$ and so admits a walk of length $h'$ to $j$. Hence $(P^k)_{ij}\ge\eta:=\min(P^{h'})_{lj}>0$. Correct.
- **⟨1⟩3 (crossings on the annuli).** The four padded rectangles of aspect six meet in the corner squares and their union contains a circuit around the square of radius $2s$ inside the annulus $(s,4s)$. The conditional lower bound given the exterior is a finite-graph statement at each mesh by A44.1 step 1, since any exterior induces a wiring between free and wired. Red crossings use the exact self-duality of the grid law, whose dual odds are again $\epsilon d$ and $d/\epsilon$. The free crossing probability at fixed size converges in the mesh limit to its A44 value, which (R) bounds below uniformly in scale. Only finitely many rectangles occur at fixed $N,T,r,R$, so the mesh threshold may depend on them without harm because the mesh limit is taken first in (4). Successive conditioning from outside in gives probability at least $p$ for each group conditional on everything outside it. Correct.
- **⟨1⟩4 (nesting).** Each circuit lies in one region of its colour and surrounds the inner square in a planar patch, so it bounds a disk. The next inner circuit lies in a connected region disjoint from the outer one and inside that disk, hence in a disk hole of the outer region and below it in the tree. Each of the $h$ gaps in a group contributes at least one transition. By the Markov property the terminal label, given the label of the first region of the group and all labels outside it, has probability at least $\eta$ of being $j$. Lemma R2 below records the iteration over groups. Correct.
- **⟨1⟩QED.** $\mathbb E(1-\eta)^{b'}\le(1-p\eta)^b$ in the blue law by iterated conditioning on the decreasing factors, then the density bound of ⟨1⟩1 transfers this to the height bonds. A terminal circuit with label $j$ is a circuit of height $j$ in the sense of §1. Summing the two extremal labels and using $b\ge c_1\log(R/r)-C_1$ gives (4). Correct.

## Supplementary verification

**Lemma R1 (no crossing of the low circuit).** *Inputs.* The setting of §1, a sample $X$, and a simple circuit $\Gamma$ of vertices of one colour with $X=1$ joined by diagonals, enclosing $A$ strictly inside the patch. A positive component $K$ of the graph of A83.1 ⟨1⟩3. *Output.* $K$ contains no vertex of $\Gamma$ and no edge crossing $\Gamma$, so $K$ lies on one side of $\Gamma$.

⟨1⟩1. Every vertex $v$ of $K$ has $X_v\ge3$.
**Proof.** $X_v>Y_v\ge1$ with $X_v\equiv Y_v\pmod2$.

⟨1⟩2. No vertex of $K$ lies on $\Gamma$ or is a side neighbour of a vertex of $\Gamma$.
**Proof.** These vertices have $X=1$ or $X=2$, since $2$ is the only neighbour of $1$ in the path. Apply ⟨1⟩1.

⟨1⟩3. An edge of $K$ that meets the curve $\Gamma$ away from vertices is the second diagonal of a face whose first diagonal is an edge of $\Gamma$.
**Proof.** Edges of $K$ are sides or diagonals by A83.1 ⟨1⟩3. A side lies on the boundary of its faces and meets a diagonal only at a shared endpoint. Two diagonals of the planar grid meet away from vertices only when they are the two diagonals of one face.

⟨1⟩4. No edge of $K$ meets $\Gamma$ away from vertices.
**Proof.** By ⟨1⟩3 its endpoints would be the two remaining vertices of a face containing an edge of $\Gamma$. They are side neighbours of vertices of $\Gamma$, contradicting ⟨1⟩2.

⟨1⟩5. QED.
**Proof.** By ⟨1⟩2 and ⟨1⟩4 the union of the edges of $K$ is a connected set disjoint from the Jordan curve $\Gamma$. It therefore lies in one complementary component.

**Lemma R2 (iteration over groups).** *Inputs.* A fixed bond configuration with $b'$ successful groups $g=1,\dots,b'$ ordered from outside in, first regions $F_g$, terminal regions $T_g$, and the label law of A83.2 ⟨1⟩2. *Output.* $\Pr(\text{no }T_g\text{ has label }j\mid\text{bonds})\le(1-\eta)^{b'}$.

⟨1⟩1. For each $g$ the region $F_{g+1}$ equals $T_g$ or is a descendant of $T_g$ in the tree of contractible interface disks.
**Proof.** The first circuit of group $g+1$ lies inside the terminal circuit of group $g$. Apply the nesting argument of A83.2 ⟨1⟩4 to these two circuits when their regions differ.

⟨1⟩2. Conditional on the label of $F_g$ and on all labels of regions that are not descendants of $F_g$, the label of $T_g$ equals $j$ with probability at least $\eta$.
**Proof.** By the Markov property of A83.2 ⟨1⟩2 the descendant labels depend on the rest only through the label of $F_g$. The tree path from $F_g$ to $T_g$ has length $k\ge h$ of the parity compatible with $j$, so A83.2 ⟨1⟩2 gives $(P^k)_{ij}\ge\eta$.

⟨1⟩3. The labels of $T_1,\dots,T_{g-1}$ are functions of the label of $F_g$ and the labels of non-descendants of $F_g$.
**Proof.** By ⟨1⟩1 each $T_l$ with $l<g$ equals $F_g$ or is an ancestor of $F_g$.

⟨1⟩4. QED.
**Proof.** Condition successively on $g=b',b'-1,\dots,1$ using ⟨1⟩2 and ⟨1⟩3, each step contributing a factor at most $1-\eta$.

## Diagnostic

No numerical checks were run. The comparisons above are finite algebra and planar topology.

## Scope of acceptance

A83.1 is accepted for any finite path graph with $h\ge3$, any two face models with identical weights (1) or their colour exchange on a common planar patch, any common pins inside it and arbitrary nonnegative exterior weights, with positive normalisations. The bound is in terms of the first law only. A83.2 is accepted for the unpinned torus height law with $N,m\ge3$, $8R\le\min(N,T)$ and $r_0\le r<R$, with the mesh limit first at fixed $N,T,r,R$, conditional on (R) of A44 including its vertical part. The constants depend only on the path graph and (R). Nothing is rejected. The use of A83.2 under pins requires averaging the conditional failure over the first law, as the study's scope says.
