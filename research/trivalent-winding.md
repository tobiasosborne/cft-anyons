# What winds in a trivalent network?

*18 December 2026. A99, proposed.*

**Question.** On a spatial circle of $N$ cells and a time interval of duration $T$, is the physically relevant winding observable a random-cluster probability?

## 1. Which observable?

For a positive graph ensemble on the torus, the geometric datum of a component $K$ is the image of $H_1(K;\mathbb Z)$ in the homology of the torus. An untagged spatial wrapping event asks whether at least one such image has nonzero spatial projection. This counts a component with two independent cycles even if all the boundary loops of its regular neighbourhood are contractible. A cylinder crossing from one time boundary to the other instead asks for a relative connection. In particular closure can turn a connection into a cycle, and should be specified before counting.

A tagged return fixes endpoints or operator insertions and, when there is a positive marked representation, tests the winding of the connecting history. The untagged event can be witnessed by a component disjoint from those endpoints. In a fusion diagram a mark cannot in general be continued as a single strand through a trivalent vertex. A charge-sensitive diagrammatic test cuts the cylinder, keeps the joint fusion space of the strands at the cut, and uses a prescribed defect or sector projector in the closure. A sector amplitude can then be expressed as a trace with a tube projection in an appropriate representation. Even when that trace is positive, the individual diagram contributions can have signs. A47 §1 gives an explicit common reference law and per-word correction for cups. A48 §2 uses that particular law to control sector ratios.

## 2. Primary examples

- For ferromagnetic integer Potts, FK bonds identify spins, giving a factor $Q$ per component before twisting. With a permutation $g$ on a seam, a base colour must be fixed by all powers $g^m$ from closed paths in its component, where $m$ is their signed seam crossing. In rank one with generator crossing $m$, the factor is $|\operatorname{Fix}(g^m)|$. A fixed-point-free permutation can still allow a winding cluster when that power has fixed points. See [Jacobsen, Ribault and Saleur, §3.3, PDF pp. 22–23, (3.24)–(3.28)](https://arxiv.org/pdf/2208.14298#page=22). For the geometric probabilities $Z(H)/Z$ indexed by torus homology and their proposed critical shape dependence see [Morin-Duchesne and Saint-Aubin, §2, PDF pp. 4–5, (2)](https://arxiv.org/pdf/0812.2925#page=4).
- A different Potts expansion uses branching domain walls. For each fixed planar net, its factor counts proper colourings of the adjacency graph of its complementary regions. This depends on adjacency, and a single cluster fugacity does not specify it. See [Fendley and Krushkal, §3, PDF pp. 6–7, (3.5)](https://arxiv.org/pdf/0806.3484#page=6).
- Oriented spider webs are another branching expansion. Their weight includes evaluation by spider relations. Lafay, Gainutdinov and Jacobsen construct cylinder webs and give a spin-interface correspondence at special weights, with coloured and oriented strands. See [§§2.1–2.2, PDF pp. 4–8](https://arxiv.org/pdf/2101.00282#page=6). This correspondence supplies a flow rule for those cylinder webs. Footnote 2 excludes the torus from that argument. Applying it would require new local identities for the Haagerup junction.

## 3. Obstruction for the bare junction expansion

**Inputs.** Take the pure Haagerup particle $\rho$ and cup and junction basis from [A94 §1](trivalent-faces.md). Write the bond as $\ell I+aU-bP-cJ$ with $b,c>0$, as allowed in [A95 §§2–3](positive-heights.md). Work with the ordinary spherical closure of two successive bond coupons on two strands.

**Output A99.1.** The bond expansion that retains the four named diagrams term by term has a negative closed configuration. It cannot itself be a positive FK measure with product activities and a positive component fugacity. In an additive grading, a uniformly labelled oriented $\rho$ strand has trivial degree.

**⟨1⟩1.** The term with $P$ at one bond and $J$ at the other has negative weight.

**Proof.** Its coefficient is $bc$. Its closed evaluation is $dx<0$ by A94.1. Moving the scalar factors into the tensors gives the same closed number.

**⟨1⟩2.** An additive assignment $h$ to the oriented particle is zero.

**Proof.** The merger $\rho\otimes\rho\to\rho$ from A94 §1 is nonzero. Degree conservation requires $h+h=h$.

**⟨1⟩QED.** The negative number at step 1 precludes positive configuration weights for this expansion, and step 2 gives the grading claim.

The obstruction involves a disk and is independent of the winding observable. It leaves open a positive representation obtained by resumming or adding labels.

## 4. A height-history estimate at fixed microscopic time

**Inputs.** Let $N\ge4$ and let $L$ be the sum of rephased bonds of [A95 §§1–3](positive-heights.md) on the full periodic height path space. Use the inequalities of A95.2, including their boundary. Decompose $L=V+\sum_{i=1}^N B_i$ with $V$ diagonal and $B_i$ the off-diagonal part of the bond changing height $i$. Put $J_0=\sup_{N,i}\|B_i\|<\infty$, which is finite because each $B_i$ is a direct sum of matrices of fixed size. Let $C$ simultaneously shift every height index by one, sending $g_j$ to $g_{j+1}$ and $r_j$ to $r_{j+1}$. On the time circle use trace closure, or $C^k$-twisted closure when indicated.

**Output A99.2.** In ordinary trace closure the continuous-time height law has the following bound. If $W$ is spatial winding by any connected graph drawn using only the horizontal support intervals $[i-1,i+1]$ of the off-diagonal events and vertical segments, then
$$
\Pr(W)\le\min\{1,\tbinom{N}{\lceil N/2\rceil}(J_0 T)^{\lceil N/2\rceil}\}.
$$
For $k=1,2$ the twist satisfies
$$
0\le \frac{\operatorname{Tr}(C^k e^{TL})}{\operatorname{Tr}(e^{TL})}
\le \min\{1,(J_0T)^N\}.
$$

**⟨1⟩1.** The ordinary and twisted traces are sums of nonnegative height histories, with each event at site $i$ changing that site's height alone.

**Proof.** Expand $e^{TL}$ in the time-ordered Dyson series around $V$. Between events $e^{sV}$ is diagonal positive and the entries of all $B_i$ are nonnegative by A95.2. A permutation in the trace gives the required endpoint identification. All series converge absolutely at finite $N,T$.

**⟨1⟩2.** For a set $S$ of distinct sites and closure $A=I$ or $C^k$, the history sum weighted by $\prod_{i\in S}n_i$, with $n_i$ the count of events at $i$, is at most $(J_0T)^{|S|}\operatorname{Tr}(e^{TL})$.

**Proof.** Mark one event at each site of $S$. Integrate the ordered marked times and sum over their $|S|!$ orders. Resumming all unmarked events yields integrands $\operatorname{Tr}(A e^{s_0 L} B_{i_1} e^{s_1 L}\cdots B_{i_m} e^{s_m L})$, where $m=|S|$ and the $s_j$ sum to $T$. For $T>0$, trace Hölder with exponents $T/s_j$ on the heat factors and operator norms on the other factors gives a bound $J_0^m\operatorname{Tr}(e^{TL})$ for each integrand. A zero interval uses the operator norm. The total ordered integration volume is $T^m$. At $T=0$ the count vanishes for nonempty $S$.

**⟨1⟩3.** A spatially winding history graph has events at at least $\lceil N/2\rceil$ distinct sites.

**Proof.** Its projection onto the spatial circle covers every edge because a cycle of nonzero spatial winding maps onto the entire circle. Vertical segments cover no edge interior. A site's horizontal support covers at most two edges, even if repeatedly used.

**⟨1⟩4.** A history closing with $C^k$ for $k=1,2$ changes every height at least once.

**Proof.** Each height's final value differs from its initial value because the shift on the six labels is fixed-point-free. Only the events at a given site change its value.

**⟨1⟩QED.** For ordinary closure use step 3 and sum the step 2 bounds over sets of $\lceil N/2\rceil$ sites, since on the event that all these sites occur the product of their counts is at least one. For twisted closure use step 4 and apply step 2 with all sites. The ratio is at most one by trace Hölder and $\|C^k\|=1$.

**Output A99.3.** In ordinary trace closure, direct time forward once through the cut interval $[0,T]$. Call an ordered sequence of events a causal chain if consecutive event centres admit lift increments in $\{-2,-1,0,1,2\}$. This includes any path using consecutive intersecting event support intervals with no backward time steps. For a fixed starting site the probability that such a chain moves at least $N$ in absolute lift displacement is at most
$$
\min\{1,(5J_0T)^m/m!\},\qquad m=1+\lceil N/2\rceil.
$$
The bound for any starting site is at most $N$ times the same bound, capped by one. The bound also holds when one requires a specified arrival site.

**⟨1⟩1.** A chain making the required displacement has at least $m$ events.

**Proof.** Each increment has magnitude at most two and $m-1$ increments are required. Retain the first $m$ ordered events.

**⟨1⟩2.** For any prescribed ordered sequence of $m$ centres the expected number of distinct time-ordered event tuples with those centres is at most $(J_0T)^m/m!$.

**Proof.** Insert the corresponding $B_i$ in increasing time, permitting the same index at distinct times. Resummation and the norm estimate of A99.2 step 2 apply. There is only one ordered simplex, with volume $T^m/m!$.

**⟨1⟩QED.** For a fixed start there are at most $5^{m-1}$ choices of the prefix lift increments. Sum the expected counts of step 2 over these choices. Sum over starting sites for the untagged bound. An arrival constraint only reduces the event.

## 5. What remains to test?

**Diagnostic.** The bounds apply to height changes after local summation over fusion channels. The first is a geometric upper bound for a graph of event supports. The second is a positive seam response with a specific fixed-point-free height twist. It gives no identification with the twelve double charges. The A99.2 bounds are exponentially small in $N$ at sufficiently small fixed $T$, and both permit order-one values at $T$ proportional to $N$. A99.3 goes to zero at every fixed $T$ and also gives exponential decay when $T/N$ is sufficiently small. A graph cycle can use backward steps in time, so that extension applies only to the ordered test. The diagram signs and the height positivity are compatible because they refer to different expansions.

**Open.** At fixed macroscopic aspect ratio $T/N$, find a reference law whose crossing or shielding controls a defect amplitude for specified tube labels. Alternatively derive a two-sided bound for a twisted ratio and identify exactly which sector projections it controls. The estimates here supply no lower bound for either test. A44's buffered random-cluster inputs assume the unbranched representation and cannot be inferred from A95.3.
