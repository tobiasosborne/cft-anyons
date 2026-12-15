# One doubling wavelet for all cluster bands

*15 December 2026. W55. Written by Sol from a proof by GPT-6.3 Astra, with an independent reading at integration. See the [proof check](reviews/cluster-bank.md).*

**Question.** Can a single circuit carry all the boundary twists of a periodic neutral-cluster word while adding the filled orbitals needed at twice the size?

**Answer in brief.** Yes, along doublings from a multiple of $4q$ for clusters of even size $q$. A block gate inserts complete clusters at a cut selected by the local word. The orbital circuit has one common phase to superpolynomial accuracy on all $q$ stable bands. The same label space embeds in the physical Hilbert tower. Identification of the physical interval algebras uses an independent duality and local generation input.

## 1. Input and statement

In a unitary fusion category take $Y=1\oplus B$ and a unit vector $\beta\colon1\to B^{\otimes q}$ with $q\ge2$ even. We require the cluster separation condition of [W51](cluster-gap.md),
$$
\rho=\max_{0<d<q}\left\|
(1_{B^{\otimes d}}\otimes\beta^*\otimes1_{B^{\otimes(q-d)}})
(\beta\otimes\beta)\right\|<1.
$$
Use the neutral sector $K_{1,n}=\mathrm{Hom}(1,Y^{\otimes n})$ with ordered-position decomposition of [W11](hopping.md#2-results). On $M_p=\mathrm{Hom}(1,B^{\otimes p})$ the right cyclic bend is $C_p$. For sufficiently large $p$ with $q\mid p$ and $0\le j<q$ put $w_{p,j}=C_p^j\beta^{\otimes(p/q)}$. Write $\zeta=e^{2\pi i/q}$ and let $\chi_{p,r}$ be the normalised sum $\sum_{j=0}^{q-1}\zeta^{rj}w_{p,j}$.

Use the labels of [W52](cluster-spectrum.md). At $n=4a$ with $q\mid a$, put $u_r\in(-1/2,1/2]$ congruent to $r/q$ and $\alpha_r=1/2+u_r$. The positive-exponent one-particle waves in band $r$ have indices in $\mathbb Z+\alpha_r$ and the reference wedge fills $(-a,a]$ in increasing order. Label its excitations by their finite ordered lists of flips $(\varepsilon,j)$, $j\in\mathbb Z+1/2$, of the modes $\varepsilon a+j+u_r$. The net particle change is divisible by $q$. The label map $T_n$ takes the resulting wedge times $\chi_{p,r}$, with $p=n/2$ plus the particle change, and vanishes on labels with a flip $|j|\ge n/8$ or $p$ below a fixed large threshold. Let $P_n=T_n^*T_n$, an increasing projection for sufficiently large $n$. The threshold and the orthogonality of the bands are justified below.

**W55.** For every sufficiently large such $n$, there is an exact isometry $V_n\colon K_{1,n}\to K_{1,2n}$ given by inserting vacancies and applying three layers of arc unitaries of width $O((\log n)^2)$. For every $A>0$,
$$
\|V_nT_n-(-i)^aT_{2n}P_n\|=O_A(n^{-A}). \tag{1}
$$
With a unitary central lift of $Y$ and central vacancy as in [W18](periodic-bank.md#2-results), the step has a compatible unital observable embedding. Along a doubling tower all later lifts together enlarge each side of a fixed proper arc by $O((\log n)^2/n)$ in angle, provided it has room for this enlargement.

## 2. Inserting a complete cluster

On $B^{\otimes L}$ the phase-$s$ subobject, $0\le s<q$, is the range of the isometry $v_s$ that places copies of $\beta$ between $s$ free labels at the left and the remaining $t\equiv L-s\pmod q$, $0\le t<q$, at the right. For $s\ne s'$,
$$\|v_s^*v_{s'}\|\le C e^{-cL}. \tag{2}$$
To see this, project the phase-$s$ word onto a subset of the full phase-$s'$ clusters. Choose one shifted cluster crossing the internal boundary in each of a disjoint list of pairs of whole phase-$s$ clusters. There are at least $L/(2q)-O(1)$ such pairs. The norm on each pair is at most $\rho$ by the separation condition, since projection onto a copy of $\beta$ has the same norm on an input as capping with $\beta^*$. Distinct pairs are tensor factors. The full phase-$s'$ projection is dominated by the product of the selected projections, proving (2).

Let $v=(v_0,\ldots,v_{q-1})$. For large $L$, (2) gives $\|v^*v-1\|\le C e^{-cL}$. The columns of $\widetilde v=v(v^*v)^{-1/2}$ are orthogonal isometries, with range projections $P_s$ differing from $v_sv_s^*$ by at most $Ce^{-cL}$. Use $P_*=1-\sum_s P_s$ for the remaining control. These are morphisms on only the first $L$ labels tested. The word $w_{p,j}$ has all complete clusters in their ordinary product form between its possible wrapped ends. This follows by moving the last $j$ strands of the last $\beta$ by the right bend and using naturality to carry the remaining whole clusters, as in [W11 proof, step 1](hopping.md#3-proofs). Thus in an interval of the ordered word preceded by $o$ labels its phase is $s\equiv j-o\pmod q$. In particular $w_{p,j}$ belongs to the range of $v_j$ for $L=p$. By (2) the Gram matrix of these $q$ unit words differs from the identity by $O(e^{-cp})$. Moving a whole cluster through the cut by bend naturality leaves $\beta^{\otimes(p/q)}$ unchanged, so $C_p^q$ fixes it. The $\chi_{p,r}$ therefore have distinct bend eigenvalues $\zeta^{-r}$ and their normalising denominators are $\sqrt q+O(e^{-cp})$.

Write the doubling layout as $a$ groups of eight fine sites. In each group retain the first four, fill the next two and leave the last two vacant. This is the merged layout of W42 at ratio two. Choose $R$ to be $\lceil(\log n)^2\rceil$ rounded up to a multiple of $q/2$, and partition the groups, starting at the cut, into blocks of widths $w\in[R,2R]$ that are multiples of $q/2$. Such a partition exists for large $n$ by dividing first by $R$ and appending the remainder to the last block. The fine arc of each block then contains $8w$ sites.

In a block with $m$ old occupied sites, let $I_b$ be insertion of $\beta^{\otimes(2w/q)}$ after the $b$th label. Put $L=\lfloor R/8\rfloor$. For $m\ge L+q$, use the isometry
$$D_m=\sum_{s=0}^{q-1} I_{b_s}P_s+ I_LP_*,
\qquad L\le b_s<L+q,\quad b_s\equiv s\pmod q,$$
where $P_s,P_*$ act on the first $L$ labels. Each insertion preserves those labels, hence carries its control range into the same, orthogonal output control range. Since each $I_b$ is isometric, this proves $D_m^*D_m=1$. For $m<L+q$ use $I_0$. Turn this word isometry into a site morphism $d$ by taking the sum over block configurations and placing the output word in the fine configuration consisting of the retained occupied sites and the designated filled details. Distinct configurations have distinct outputs. Its range is orthogonal to that of vacancy insertion $v_0$ because the new filled sites in each block are vacant under $v_0$. The unitary $dv_0^*+v_0d^*+1-v_0v_0^*-dd^*$ therefore implements $d$ after vacancy insertion. These block gates give one layer.

On a word of phase $j$ where the block is preceded by $o$ particles and has $m\ge L+q$, $D_m$ differs from $I_{b_s}$ on that word by at most $2\|(1-P_s)w_{p,j}\|\le Ce^{-cL}$ for $s\equiv j-o$. The ideal insertion is exact also when $w_{p,j}$ wraps across the seam. Indeed the global cut $b=o+b_s$ has $b\equiv j$ and $0<b<p$. Then $0\le b-j\le p-q$. Insert first at cut $b-j$ in $\beta^{\otimes(p/q)}$, before the last $j$ strands that are bent, and apply the right bend on those strands. Naturality moves the insertion to cut $b$ without a scalar. The result is $w_{p+2w,j}$. Earlier ideal insertions add a multiple of $q$ to the offset of every later block, so they preserve the latter's test phase. A telescoping sum compares actual insertions with the ideal ones on a configuration where all blocks have $m\ge L+q$. It costs $Ce^{-cL}$ per block. Passing to $\chi_{p,r}$ adds $O(e^{-cp})$ for the change of normalisation, uniformly over the finitely many $r$.

The configurations with a sparse block have small total weight on the entire stable subspace. At each twist every stable wedge fills all plane waves with $|\kappa|\le\pi/8$ since its flips are within $\pi/4+\pi/n$ of the Fermi points. These waves number $d_n\ge n/9$ for large $n$. For a unit vector in the stable orbital span and an old block arc $A$, use the decomposition into the exterior product of the $d_n$ common waves and a vector in their orthogonal complement. As in [W20 item 3](dimer-bank.md#3-proofs), applying $e^{-1_A/2}$ to each one-particle factor bounds the expectation of $e^{-N_A}$ by the Gram determinant on the common waves. It is at most $\exp[-(1-e^{-1})d_n|A|/n]$ since each common wave has probability $|A|/n$ there. Thus $\Pr(N_A<L+q)\le\exp[L+q-(1-e^{-1})4R/9]\le e^{-c'R}$ for some $c'>0$ and all large $n$. In particular all stable wedges have $p\ge d_n$, making $P_n$ increasing at large sizes. Summing this tail over blocks and taking its square root controls the norm on the sparse configurations. On each bad configuration the actual and ideal images both have unit word norm. Occupation patterns remain orthogonal and the $q$ bands are finite in number. This proves an operator-norm error $O_A(n^{-A})$ for every $A>0$ between the block insertion and the map that appends the site-ordered filled detail wedge and replaces each $\chi_{p,r}$ by $\chi_{p+2a,r}$. There is no wedge sign since the filled slots occur in adjacent pairs.

## 3. Routing and the common phase

Use the balanced bank of [W42](variable-bank.md#2-results) and [W45](variable-routes.md#1-two-choices-on-the-vacant-stream) from $4a$ to $8a$, with $D=a$, cutoff $g(x)=G(x/h)$, $h=a/8$ and $G$ of Gevrey order $1<\sigma<2$. The occupied run has phase coefficient $s_D=(-1)^{D+1}=-1$ because $q$ is even and $q\mid a$. The bank sends the filled detail orbitals and the coarse sea to the fine sea at every twist. Let $c_\alpha$ be its determinant relative to the increasing reference wedges and site-ordered filled details at $0<\alpha\le1$.

In the momentum bases the occupied determinant is a permutation sign times the product of the $2\times2$ block determinants, which are $e^{i\pi s_D g(k+\alpha)}$ on the mixing interval. The inverse filled detail frame contributes $e^{-i\pi(\alpha-D)(2D-1)}$ times a constant, as in W42 item 4. Hence away from switches
$$
\frac{c_\alpha'}{c_\alpha}
=-i\pi(2D-1)+i\pi s_D\sum_{k\in\mathbb Z}g'(k+\alpha).
$$
In these fixed residue frames there is no jump at a switch. The columns on both sides agree when the cutoff attains $0$ or $1$, including the minus sign of the detail column at the latter endpoint. Integrating the logarithmic derivative is therefore valid also up to $\alpha=1$. The Fourier coefficients of the periodic sum are $\widehat{G'}(mh)$ for $m\in\mathbb Z$. The zeroth is $1$, and integration by parts gives $O_B((h|m|)^{-B})$ for $m\ne0$ and every $B>1$. Consequently, uniformly for $\alpha=1/2+u\in(0,1]$,
$$
\frac{c_\alpha}{c_{1/2}}=e^{-2\pi iDu}+O_A(a^{-A}) \qquad(A>0).
$$
The leading phase is one at each $u_r$ because $q\mid D$, and $c_{1/2}=(-i)^D$ by W45 item 2. The exact bank routes each stable flip with coefficient one by W42 item 3, since $|j+u_r|<a/2+1/2\le a-h$ for large $a$. The order of the creation and annihilation operators is unchanged under exterior transport. Thus the same phase comparison applies in operator norm on all stable wedges, not just on the references.

The balanced line bank has cut index zero and decaying kernel by W42 and W45. [W43 items 3 and 4](variable-circuit.md#2-results) approximate its fibres uniformly by two layers of width $O((\log n)^2)$ with error $O_A(n^{-A})$ for every $A$. One physical circuit suffices. Lift the one-body gate on each arc by ordered minors as in W10 and translate it by the physical rotation. By the seam calculation in W43 item 6 and W11, on a bend block with seam factor $\gamma$ the lift acts by the exterior power of the fibre at $\bar\gamma$. Here $\gamma_r=-\zeta^{-r}$ as $p$ is even, so the bank is evaluated at $\bar\gamma_r=e^{2\pi i\alpha_r}$. This use of conjugate parameters matters for twists other than $\pm1$. Exterior powers cost at most $2n$ times the scalar circuit error. Combining with §2 gives (1).

## 4. The tower and its physical space

The three layers consist of local arc unitaries, so W18 item 7 gives the unital injective embeddings with the stated lift and central vacancy. The first four slots of each group differ from their exact doubled positions by at most three sites. The W18 hull and the three layers therefore enlarge supports by $O((\log n)^2/n)$ in angle in each step, including across the seam. Along $n_j=2^j n_0$ the sum of those collars from size $n_j$ onward is bounded by the same order. Intertwining gives the tower representation of the inductive observable algebra on the Hilbert space direct limit $\mathcal K$ with injections $J_n$. Operators whose lifts have disjoint arc supports at a common stage commute there.

Set $\widehat T_n=(-i)^{n/4}T_n$. The phase in (1) gives $V_n\widehat T_n=\widehat T_{2n}P_n+O_A(n^{-A})$. Since the projections $P_n$ exhaust the label space $\mathcal H$, the summable errors prove $J_n\widehat T_n\to W$ strongly with $W\colon\mathcal H\to\mathcal K$ isometric, by telescoping first on each stable span, as in [W32 item 4](dimer-tower.md#3-proofs).

With the spectral input of W52, the ground-subtracted $K_n\ge0$ reduces the stable range, has the W52 energies there and has a lower bound tending to infinity on the complement. On stable labels the sine dispersion dominates a fixed positive multiple of $\sum|j+u_r|$ uniformly for large $n$. This sum has finitely many labels below any fixed bound. Thus finite label truncation, convergence of each eigenvalue and (1) give
$$
\big\|J_ne^{-tK_n}J_n^*-We^{-tK}W^*\big\|\longrightarrow 0\qquad(t>0)
$$
with the limiting label energy $K$. Real time and rotations by lattice shifts divisible by $2q$ converge strongly on $W\mathcal H$ by fixed-label convergence and contractivity. This uses the W52 eigenphases and the same common rephasing on every band.

For the local comparison let $\mathcal M(I)$ be generated by represented arc observables whose lifts stay in a compact subarc of $I$ at every later stage. The tower provides the geometry and isometry in the compression criterion of [W35](dimer-net.md#4-proofs). Suppose $\mathcal B(I)$ on $\mathcal H$ is generated by limits $Y$ of uniformly bounded families $Y_n$ supported in compact subarcs of $I$ along these doubling sizes. Require $Y_nT_n\xi-T_nY\xi\to0$ and the corresponding limit for adjoints on each label. If also $\mathcal B(I')'=\mathcal B(I)$, then
$$
W^*\mathcal M(I)W=W^*\big(\mathcal M(I)\cap\{WW^*\}'\big)W=\mathcal B(I).
$$
Indeed, for a bounded label limit and its adjoint, take natural-family representatives of the same norm in the finite arc algebra, possible by discarding the kernel of its neutral representation. Their later lifts stay in $I$ for sufficiently large starting sizes. The weak cluster points of these representatives in the tower intertwine $W$ with the label limit, also for the adjoint, so they reduce $W\mathcal H$. This proves the lower inclusion. The corresponding reducing representatives for complementary arcs commute in the tower with $\mathcal M(I)$, so every compression commutes with $\mathcal B(I')$ and belongs to $\mathcal B(I)$ by the stated duality. [W54](cluster-net.md) gives these two properties on the cluster labels, hence this criterion applies.

## 5. Scope and check

Transport uses the separation of the cluster patterns and the label convention, independently of the Hamiltonian gap. The heat and physical arc identifications have the additional hypotheses in §4. The conclusion concerns the range of $W$. Surjectivity onto the Hilbert tower and refinements of arbitrary size ratio remain open here. For half-$E_8$, $B=x$ and its central lift are the original site choices, with the lift supplying the crossings. Using the four-particle cluster word here requires the separate W51 input about $\beta$.

The [proof check](reviews/cluster-bank.md) records the phase and seam tests. Numerical orbitals check the occupied determinants at $q=4,6$. They give no estimate on the word gates, the Hamiltonian or the local net.
