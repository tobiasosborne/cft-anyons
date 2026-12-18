# Can we see the charge twist in a single random-cluster configuration?

*18 December 2026. A108, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** On the sum of all six Haagerup simples, which winding configurations contribute to the shifted height trace? How does their law differ from the ordinary periodic random-cluster law?

**Idea.** Transport the height by the invertible simple $g_1$ when traversing the time period. This fixes just one of the ten vertices of the fine graph. The effect depends on which regions of a configuration can carry a noncontractible time path.

## 1. The ten heights

**Inputs.** Use the bimodule $u$ and the labelling of [A101.1](sum-vertex.md), $\alpha=g_1$, $d=d_\rho$, $\delta=d_u$ and $Q=\delta^2=3(1+d)$. Use the path basis and reversal in [G5 §§1–3](alternating.md), the pointed associator convention of [HJ10 §2](haagerup-overlap.md) and the trivial-seam action $C$ of [A107 §1](height-twist.md) on words of $Y=u\bar u$.

**Output A108.1.** There is a fine path basis with the positive cup coefficients of G5 in which $C$ applies the same height permutation $P$ at every vertex,
$$
     g_i\mapsto g_{i+1},\qquad r_i\mapsto r_{i+1},\qquad
     n_i\mapsto n_{i+1},\qquad u\mapsto u .
$$
The two-step matrix on the six even heights, with the three $g_i$ first, is
$$
      B=\begin{pmatrix}J&J\\J&4J\end{pmatrix},
      \qquad J_{ij}=1\quad(0\le i,j\le2).
$$
It satisfies $PB=B$ on this colour and has just two nonzero eigenvalues $Q$ and $q=3(1-1/d)$.

**⟨1⟩1.** Each even $g_i$ has just the neighbour $u$. Each $r_i$ has exactly the four neighbours $u,n_0,n_1,n_2$. All edges are simple.

**Proof.** The neighbours are summands after tensoring on the right by $u$. Apply A101.1 steps 2 and 3. Counting common neighbours gives $B$. Its range consists of vectors constant on each of the two triples. There its matrix is three times the symmetric matrix with rows $(1,1)$ and $(1,4)$. Use $d^2=1+3d$.

**⟨1⟩2.** Left tensoring by $\alpha$ admits unitary identifications $w_a:\alpha a\to P(a)$ for all ten heights such that the composite of three successive identifications is the canonical $\alpha^3 a\to a$.

> **⟨2⟩1.** For the action functor $D(a)=\alpha a$, the isomorphism $h:D^3\to 1$ from the pointed product satisfies $Dh=hD$.
>
> **Proof.** The two reductions of $\alpha^4$ to $\alpha$ agree by the trivial pointed associator in HJ10. Tensor this equality on the right by each height, using associativity of the 2-category.
>
> **⟨2⟩2.** On a three-cycle choose the first two identifications freely and the last to make the triple product $h_a$ at the starting vertex.
>
> **Proof.** All maps are unitary. If $w_{P^2 a}D(w_{Pa})D^2(w_a)=h_a$, applying $D$ and multiplying by $w_a$ gives the cyclic equation at $Pa$ by substep 1 and naturality $w_a h_{Da}=h_{Pa}D^3(w_a)$. Repeat once.
>
> **⟨2⟩QED.** The action on objects is given by A101.1. At the single fixed simple $u$ the discrepancy in the equation is a scalar of modulus one. Rescale $w_u$ by a cube root of its inverse.

**⟨1⟩3.** Edge vectors can be chosen to be permuted under this transport, including the reversed edges.

**Proof.** For an isometry $f:b\to au$ transport to $(w_a\otimes1_u)D(f)w_b^*$ with the associativity maps understood. Its third iterate is $f$ by step 2 and naturality. Every forward edge is in an orbit of length three since its even end moves. Choose one unit vector per orbit and transport. The reversal of G5 §3 step 1 uses the adjoint, a cup on the right and a ratio of dimensions. These commute with the transport since $P$ preserves dimensions.

**⟨1⟩QED.** The action in [L3 §2 item 5](tube-paths.md) on a path based at $a$ uses the sole isometry $w_a^*$ into $\alpha a$ and dimension factor one. Insert the identities from step 2 at intermediate vertices. The neighbouring identifications cancel and each edge moves as in step 3. G5 §3 steps 3–4 still apply to this paired choice of edge bases. This gives the permutation action and step 1 gives the matrix assertions.

## 2. A twist on the fine torus

**Inputs.** Use the unstaggered checkerboard and notation $N,M,t$ of [A103.1](vertex-winding.md) with $0<t<\lambda$. Let $Z_0$ be the complete periodic height trace and $Z_1$ the same trace with $C^{-1}$ inserted. Retain the graph $\Gamma$ of A103.1. Write $\mathbb P$ for its ordinary periodic random-cluster reference and $\mathbb P_{\rm cl}$ for its distribution after summing ordinary closed heights. Use the ranks $B_i$ of A103.2. On $B_1$ let $2r$ be the number of essential boundary circles, and let $p$ be the time component of their common primitive slope in spatial and time periods, up to simultaneous sign.

**Output A108.2.** The multiplier $R$ before normalisation in A103.1 (3) and the twist ratio are exactly
$$
 \begin{aligned}
 R&=6\,\mathbf 1_{B_0}+\big(1+(q/Q)^r\big)\mathbf 1_{B_1}
                         +(4/Q)\mathbf 1_{B_2},\\
 \frac{Z_1}{Z_0}&=\mathbb P_{\rm cl}(B_1,\ 3\mid p)
                           +\frac14\mathbb P_{\rm cl}(B_2).            \tag{1}
 \end{aligned}
$$
In the first line the middle term is evaluated only on $B_1$. For $M=N$ and $t=\lambda/2$ one has
$$
  \mathbb P_{\rm cl}(B_2)=\tfrac23\mathbb P_{\rm cl}(B_0),\qquad
  \frac{Z_1}{Z_0}\ge\frac1{10+4\delta}.                                \tag{2}
$$

**⟨1⟩1.** In the lifted torus picture, translating by one time period applies $P$ to the labels for the shifted trace. The blue regions carry odd heights and the complementary red regions even heights.

**Proof.** A108.1 gives the time identification in $\operatorname{Tr}(C^{-1}T)$ for the checkerboard $T$. Since $C$ commutes with the cups, A103.1 step 1 regroups this trace too. The heights between $u$ and $\bar u$ in a cell are odd. An internal cup interrupts that height in time and a boundary cup joins two such heights across neighbouring cells. These are precisely the vertical deletion and horizontal addition for blue in A103.1 step 2.

**⟨1⟩2.** For an interface diagram with $\ell$ circles, remove the disk circles starting from the inside. Each removed circle supplies $\delta$ in both readings whenever the surrounding labels are admissible.

**Proof.** On each lifted disk use [G4 §3 step 3](graph-circle.md). The sum of the neighbouring dimensions divided by the outside dimension is $\delta$. Other lifts use the translated choice, with the same weights by §1. The trivial monodromy of a disk makes this a single sum per disk downstairs. As in [A45.1 step 2](path-heat.md), the remaining annuli and the torus after filling disk holes have weight one per compatible labelling. This uses only the local height formula. The factors multiply by the same dimension ratios across a seam because $P$ preserves them.

**⟨1⟩3.** On $B_0$ the two residual counts in ordinary and shifted order are $(6,0)$ and on $B_2$ they are $(4,1)$.

**Proof.** By A103.2 step 1 the remaining torus is red on $B_0$ and blue on $B_2$. Its label is arbitrary in the ordinary trace. The shifted trace requires a fixed point of $P$ in that colour, since a generator with one time period can be taken off the removed disks. Use §1.

**⟨1⟩4.** On $B_1$ the ordinary residual count is $Q^r+q^r$. The shifted count equals it for $3\mid p$ and is zero otherwise.

> **⟨2⟩1.** A red annulus needs an even label fixed by $P^p$, which is possible precisely for $3\mid p$.
>
> **Proof.** A generator runs along the common slope. There is at least one annulus of each colour. Apply §1.
>
> **⟨2⟩2.** In the admissible case choose a transverse generator with time component $k$. The count is $\operatorname{Tr}(P^{\pm k} B^r)$ on even labels.
>
> **Proof.** After filling the disk holes, disjoint primitive parallel circles cut the torus into a cyclic list of annuli. A transverse simple curve can meet each boundary exactly once by joining arcs across successive annuli. The two generators can be taken to be this transversal and one boundary circle. Each annulus label extends around the latter by substep 1. From an even label, traverse $2r$ graph edges with final label prescribed by translating the initial one around the transversal. The edges are simple by §1. This gives the trace with sign fixed by the choice of direction.
>
> **⟨2⟩QED.** Since $r\ge1$, $P^{\pm k}B^r=B^r$. Use §1 to evaluate the trace. The ordinary count uses the same calculation with trivial transport.

**⟨1⟩5.** Equation (1) holds.

**Proof.** In A103.1 step 3 divide the counts including disk factors by $\delta^\ell Q^g$, with $g=1$ only on $B_2$. This gives the first line by steps 2–4. Take the ratio between the shifted and ordinary counts separately on each graph and average under the ordinary closed-height law. This gives the second line.

**⟨1⟩QED.** On the stated square write $p_i=\mathbb P(B_i)$. A103.2 gives $p_2=Qp_0$ and $p_1\le 2\delta p_0$. The ordinary masses of ranks zero and two before normalising are $6p_0,4p_0$. The rank-one mass is at most $2p_1$. Keep the rank-two summand of the numerator in (1). This proves (2).

**Scope.** The probabilities are for the expanded, positive fine model at zero staggering. The shift is a trace insertion. Equation (1) uses no choice of a particular travelling probe and no large-size limit.
