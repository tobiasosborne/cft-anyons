# Can distant data change a small patch of heights?

*18 December 2026. A83, by GPT-6.3 Astra. [Review record](reviews/height-shielding.md).*

**Question.** Compare two copies of the closed path model on a finite path graph. In each copy pin all but a small part of a row. The pins agree on a collar of that part and can disagree everywhere else. Can we control the change in the conditional probabilities without a uniform crossing estimate for the pinned model?

**Idea.** Forget which of the two heights at each site came first. Where the heights differ, the signs of the differences are constrained by nearest neighbours. The remaining face weights couple these signs ferromagnetically. A circuit of lowest height blocks one sign and a circuit of highest height blocks the other. We can estimate failure in the first copy alone and then average out its pins.

## 1. Two copies of a face model

**Inputs.** Fix the path graph on $1,\ldots,h$ with $h\ge3$, adjacency matrix $M$, Perron value $d$ and positive Perron vector $\psi$. Draw a square grid with blue vertices and red dual vertices at its face centres. Join each blue vertex to the four adjacent red ones. Each resulting quadrilateral has vertices $a,b,c,e$ in cyclic order, with $a,c$ blue and $b,e$ red. Use the same letters for their heights. Fix the two height parities by colour and require differences of one in absolute value along each side. In each face use the weight
$$
          \mathbf 1_{b=e}+\epsilon\,\mathbf 1_{a=c}
                              \frac{\sqrt{\psi_b\psi_e}}{\psi_a}        \tag{1}
$$
or the same formula with colours exchanged, where $\epsilon>0$. Use identical choices in the two copies on a common planar patch, with probability proportional to the product. Allow arbitrary nonnegative exterior weights depending only on the boundary and exterior. Inside the patch we may pin an arbitrary common set of vertices to the **same** heights in both copies. Take only laws with positive normalisation.

Let $A$ be a set of vertices inside the patch. Write $\mathcal B$ for the event that there are two simple circuits enclosing $A$ strictly inside the patch. One consists of vertices of height $1$ and one of vertices of height $h$. Each uses the edges of its own colour, the diagonals of quadrilaterals. Require $A$ strictly inside each circuit. For probability laws on finite sets use $\|\mu-\nu\|_{\rm TV}=\frac12\sum_x|\mu(x)-\nu(x)|$.

**Output A83.1.** If $\mu,\nu$ are the two laws, then
$$
                \|\mu_A-\nu_A\|_{\rm TV}\le \mu(\mathcal B^c).          \tag{2}
$$
No uniform control of the right side for prescribed pins is required.

**⟨1⟩1.** In independent samples $X,Y$, condition on their unordered pair of heights at each vertex and fix their ordered boundary and exterior data. On vertices of disagreement write $\sigma=\operatorname{sign}(X-Y)$. Adjacent disagreements have the same sign, and this condition suffices for all edge constraints within the patch.

**Proof.** Heights at a given vertex have the same parity in the two copies, hence a nonzero difference has magnitude at least two. Along a side it changes by at most two, so cannot change sign between disagreements. At an agreement vertex swapping the other endpoint preserves validity in both copies. At two disagreements the common sign gives the original ordering or its simultaneous reversal, each valid.

**⟨1⟩2.** After imposing the equalities in step 1 each face weight in the product law is constant in the remaining signs or has the form
$$
                        c_0+c_1\mathbf1_{\sigma_i=\sigma_j},
                              \qquad c_0,c_1\ge0 ,                    \tag{3}
$$
for two opposite disagreement vertices.

> **⟨2⟩1.** Only a face with precisely two opposite disagreements can depend on the relative signs.
>
> **Proof.** In every other case all disagreements on the face are connected by sides, or there are none. Reversing all signs exchanges the two factors, fixing their product.
>
> **⟨2⟩2.** Suppose $a,c$ disagree and $b,e$ agree. The two agreed heights are the same $k$, and the unordered pairs on $a,c$ are both $\{k-1,k+1\}$. For (1) the two-copy weight at equal signs is
> $$
>            (1+\epsilon\psi_k/\psi_{k-1})
>            (1+\epsilon\psi_k/\psi_{k+1}),
> $$
> and at opposite signs it is one. For the colour-exchanged weight these two values are
> $$
>            (1+\epsilon\psi_{k-1}/\psi_k)
>            (1+\epsilon\psi_{k+1}/\psi_k),\qquad
>               \epsilon^2\psi_{k-1}\psi_{k+1}/\psi_k^2 .
> $$
>
> **Proof.** A pair of distinct heights has at most one common neighbour in the path. This forces the four height sets. Substitute them in the two choices of (1). If $b,e$ disagree instead, exchange the colours and the two choices.
>
> **⟨2⟩QED.** Both equal-sign weights dominate the corresponding opposite-sign weights. Use their differences for $c_1$.

**⟨1⟩3.** Introduce connections between adjacent disagreements and optional connections between opposite disagreements in (3). Conditional on this graph and the unordered heights, each connected component missing the boundary has a free fair sign, independently of the others.

**Proof.** Expand the product of the sums (3), marking the edge $ij$ when selecting the second term. For fixed choices the only sign conditions are equalities on the indicated edges and the prescribed boundary signs. Common pins are agreement vertices. Summing over signs gives the stated uniform product on the free components. Choices with inconsistent boundary signs have zero weight.

**⟨1⟩4.** On $\mathcal B$ for the first sample, no disagreement component meeting $A$ reaches the boundary.

**Proof.** A positive component cannot use a vertex where $X=1$, or a vertex adjacent to one by a side, since there $X=2$ is the lowest height of its parity. Thus it cannot touch the low circuit. An edge crossing that circuit in its interior would have to be the other diagonal of a face, with both endpoints adjacent by sides to low vertices. This too is impossible. A negative component is blocked in exactly the same way by the high circuit, using $h$ and $h-1$. Each enclosing circuit separates $A$ from the boundary in the planar patch.

**⟨1⟩QED.** Flip all free components meeting $A$, using only the graph and agreement set to decide which ones to flip. Step 3 preserves the joint law. By step 4, except with probability at most $\mu(\mathcal B^c)$ this replaces the first sample on $A$ by the second one. The coupling of the original first and the modified second gives (2). The decision to flip does not condition on the circuit event.

## 2. Extremal circuits in the unpinned law

**Inputs.** On a torus use $N$ blue columns and $m$ rows of time spacing $\epsilon=T/m$, with (1) on horizontal blue edges and its colour exchange on vertical ones. Use $N,m\ge3$. Time is measured in the same units as in [A44 §1 (R)](critical-rectangles.md), assumed here. Let $\mathbb P_{N,T,m}$ be the unpinned height law. Take a planar square patch of radius $R$ in the maximum norm, with $8R\le\min(N,T)$. Write $\mathcal B(r,R)$ for the two circuits of §1 enclosing the square of radius $r$ in the concentric open annulus of radii $r,R$. A fixed displacement of a bounded number of lattice spacings in a box can be absorbed by the buffers.

**Output A83.2.** There are $C,\alpha,r_0>0$ depending only on the graph and the crossing input such that for $r_0\le r<R$,
$$
       \limsup_{m\to\infty}\mathbb P_{N,T,m}(\mathcal B(r,R)^c)
                                      \le C(r/R)^\alpha .              \tag{4}
$$
The mesh limit is first at each fixed $N,T,r,R$.

**⟨1⟩1.** Expand (1) by choosing one of its two terms in every face. The law of the chosen bonds has density bounded above by $h d^2$ with respect to the blue random-cluster grid law of [A53 §1](arc-heat.md). Here a bond joins the two heights required equal by the chosen term.

> **⟨2⟩1.** For a bond configuration with $\ell$ interface loops the summed weight of the labels, apart from the powers of $\epsilon$, is between $d^\ell$ and $h d^\ell$.
>
> **Proof.** The two terms are the identity and the backtrack of [G5 item 3](alternating.md) across the changing diagonal. With the constant-height bonds thickened, regions carry one label and the two sides of an interface carry neighbouring labels. Each bend has exactly the square-root ratio of [G4 §3 step 3](graph-circle.md). Summing inside each innermost contractible interface contributes $d$ by $M\psi=d\psi$. Without essential interfaces the remaining region has at least one choice of its parity and at most $h$. Otherwise the remaining regions are cyclic annuli with alternating colours, so the number $e$ of essential interfaces is even. The remaining sum is the trace of $M^e$ on one parity. It is at least $d^e$ by the restricted Perron vector and nonnegative eigenvalues of the even power, and at most $h d^e$ by the norm.
>
> **⟨2⟩2.** If $k$ is the number of blue components, $n_o$ the absent vertical edges and $n_e$ the present horizontal edges, then
> $$
>                 \ell=2k-2g-n_o+n_e,\qquad g\in\{0,1\}.
> $$
>
> **Proof.** As in [A43.2 step 2 substep 3](heat-gluing.md), the thickened blue graph has Euler characteristic $n_o-n_e$, since its $Nm$ vertices support $Nm-n_o+n_e$ edges. Its boundary consists of the interfaces. Its components have total genus at most one on the torus.
>
> **⟨2⟩QED.** Restore $\epsilon^{n_o+n_e}$. The comparison weight is $(\epsilon/d)^{n_o}(\epsilon d)^{n_e}(d^2)^k$. By the two substeps the unnormalised ratio lies between $d^{-2}$ and $h$. Normalisation gives the assertion.

**⟨1⟩2.** Under this coupling, conditional on the bonds, successive labels inward across nested contractible interfaces follow the transition matrix
$$
                       P_{ij}=M_{ij}\psi_j/(d\psi_i).                  \tag{5}
$$
For each of the two extreme labels $j=1,h$, $P^k_{ij}$ is bounded below by a fixed positive number for all $k\ge h$ of compatible parity.

**Proof.** Remove all branches inside one contractible loop by the summation of step 1. The factor depending on the inner label $j$ at fixed outer $i$ is $M_{ij}\psi_j/\psi_i$. Its sum is $d$. Keeping one inward branch and repeating gives (5) conditional on the label of the starting region. For $k=h,h+1$ of compatible parity the path admits a walk of length $k$ between the prescribed endpoints by adding backtracks. Take the positive minimum over these entries. For larger $k$ write the power as a preceding stochastic power of even length followed by $h$ or $h+1$ steps as appropriate.

**⟨1⟩3.** Under the blue random-cluster grid law there are at least $b\ge c_1\log(R/r)-C_1$ disjoint groups of concentric square annuli. For either chosen terminal colour, each group has probability at least $p>0$ of containing $h+1$ successive surrounding bond circuits of alternating colours ending at that colour, even conditional on its exterior, for sufficiently fine meshes.

> **⟨2⟩1.** In the annulus with radii $s,4s$ a circuit of a fixed colour has uniformly positive lower probability for $s$ sufficiently large.
>
> **Proof.** Use four long rectangles around the four sides, with the top and bottom running horizontally between $-3s$ and $3s$ in the long coordinate and between $2s$ and $3s$ in absolute transverse coordinate. Use the rotated rectangles at the sides. The horizontal and vertical crossings meet in the four corner squares. Their union contains a circuit surrounding the inner square, by following successive crossings around it and removing loops of zero winding. There is proportional padding inside the annulus. Apply [A44.1](critical-rectangles.md) to each crossing and positive association of that colour with the exterior fixed. For the grid statement use the free padded rectangle bounds before taking the mesh limit, decreasing the constants by a fixed factor. They hold at each fixed size on all sufficiently fine meshes by the free event-order convergence of A44.1 and A53.1 step 1. For red the same conditional lower comparison uses the dual free boxes in A44.1.
>
> **⟨2⟩QED.** Separate successive annuli by taking a factor of eight in radius and group them in lists of $h+1$ from outside in. Choose the initial colour so the last is as prescribed. Apply ⟨2⟩1 successively by conditioning on each annulus exterior. This gives fixed $p>0$ depending only on the data, with the indicated count. At fixed sizes there are only finitely many rectangles.

**⟨1⟩4.** Fix $j=1$ or $h$ and use the colour of that height for the terminal circuits. If $b'$ groups succeed, the conditional probability of missing height $j$ on all their terminal circuits is at most $(1-\eta)^{b'}$ for a constant $\eta>0$.

**Proof.** Choose the nested circuits from the bonds alone. A circuit lies in a single thickened region of its colour. Following the branch of surrounding regions toward the centre, successive opposite-colour circuits are separated by at least one contractible interface. Indeed each circuit separates the inner square from the torus exterior. An intervening interface surrounding the square is a boundary of a hole of the outer region on its disk side. Equivalently, a path out from the centre through the nested interface disks visits these regions in reverse order, with intervening side branches omitted. Thus in each successful group the first to last circuit requires at least $h$ transitions of (5). Even if the first region is shared with the preceding group, step 2 gives the lower bound $\eta$ on the terminal label conditional on the first and all preceding labels. Iterate over successful groups.

**⟨1⟩QED.** By step 3 successive conditioning in the blue law gives $\mathbb E(1-\eta)^{b'}\le(1-p\eta)^b$. Apply step 1 to this bounded nonnegative function of the bonds and then step 4. Use the construction separately for both extreme labels and sum the failure bounds. The logarithmic count gives (4), increasing $C$ for short lists.

**Scope.** The sign comparison in §1 applies to arbitrary common pins. The probability in (4) is unconditioned. Its use with pins requires averaging the conditional failure in the first law. The ordering and the two extreme heights use a path graph.
