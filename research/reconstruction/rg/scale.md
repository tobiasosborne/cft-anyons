# Does a reflected blocking reach a fixed physical time?

**PR129 · Proposal · 22 December 2026.** Proposals by GPT-6.3 Astra. [PR130 §A](scale-check.md#a-audit-by-step) gives same-model qualifications for cuts, spacings and marked products. See [§10](#10-adversarial-check-of-the-binary-proposal) for the repair to PR128 C5. All new results await a different-model review. [Guide and source provenance](README.md) · [Claim register](../../README.md)

The first result concerns the original Hamiltonian alone. Under a strict joint purity margin its thermal limits necessarily contain infinitely many unit levels. It uses no blocking estimates or provisional inputs. The later results concern actual positive contractions of a tensor network. The original interaction is supplied throughout. Neither result chooses a critical interaction from the category.

## 1. A lower heat bound and a nontriviality test

**Inputs.** Use the exact data, turns and full even schedule of [PR10 §§1–3](../pressure.md), including (R) and $\mathcal D=\dim\mathcal C>1$. Write $D_{z,n}=n(\Lambda_n-L_{z,n})$ with the common unit subtraction, and
$$
 W_n(b)=\sum_z d_z\operatorname{Tr}e^{-bD_{z,n}},\qquad
 a_n=n(\Lambda_n-n f),\qquad |a_n|\le K .
$$
Here $f,K$ are from PR10 T-B (3), $d_z=d_{Fz}$, $G_1(n,T)=\mathcal D^{-1}e^{T\Lambda_n}W_n(T/n)$ is the spatial unit trace of T-A, and $T$ is microscopic time. Assume

* a bounded unit trace at one fixed $b_*>0$ on all sufficiently large even rings,
* a unique joint ground with all other joint scaled energies at least $g>0$ there.

The first strict test in PR10 (4) suffices for both by T-C step 1. The second strict test, preparation and wave measurements are absent.

**Output S1.** There are $c,C,T_0>0$ such that
$$
\begin{split}
 p(T)&=\lim_{n\to\infty,\ n\ {\rm even}} n^{-1}\log G_1(n,T),\\
 c/T&\le p(T)-fT\le C/T\qquad(T\ge T_0),\\
 \log\operatorname{Tr}e^{-bD_{1,n}}
       &\ge c/b-Kb-\log\mathcal D\qquad (bn\ge T_0).
\end{split}                                                     \tag{S1}
$$
This gives infinitely many unit levels in every subsequential limit with trace convergence at every positive time. Moreover $a_n$ has a uniform strictly positive lower bound eventually. No limit of $a_n$ or identification of a central charge is asserted.

**⟨1⟩1.** For every fixed $T>0$ there is a nonincreasing list $r_i(T)\ge0$ with $r_1(T)>0$ such that $G_1(n,T)=\sum_i r_i(T)^n$ for all sufficiently large even $n$, with a threshold independent of $T$.

**Proof.** Fix one sufficiently large even $n_0$ in T-A. Take the absolute eigenvalues of the spatial unit mesh matrices of T-A step 2 in decreasing order with zeros appended. Their $n_0$th power sums converge to $G_1(n_0,T)$. Extract a coordinatewise limit along increasing meshes. Entry $i$ is bounded by $C_T i^{-1/n_0}$, so for every even $n>n_0$ the sums converge to the stated series. The unit trace is positive. This proof only uses the reviewed limiting traces. It requires no identification of meshes at different $T$.

**⟨1⟩2.** One has $p(T)=\log r_1(T)$, $u(T)=p(T)-fT\ge0$ is nonincreasing, and
$$
 W_n(b)\ge \mathcal D\exp(nu(bn)-ba_n).                            \tag{S2}
$$

**Proof.** Bound the $n$th power sum below by its largest term and above by $r_1^{n-n_1}G_1(n_1,T)$ for a fixed even $n_1>n_0$. Take roots. By the formula for $G_1$ and the bulk bound, $u(T)$ is the limit of $n^{-1}\log W_n(T/n)$ as $n$ tends to infinity at fixed $T$. Every term of this limit is nonnegative and nonincreasing in $T$ by T-A. The lower estimate on the power sum gives (S2).

**⟨1⟩3.** For some constants $C_1,B>0$, $W_n(b)\le e^{C_1/b}$ for $0<b\le1$, $u(T)\le C_1/T$, and at least one joint energy lies in $[g,B]$ at every sufficiently large even size.

> **⟨2⟩1.** The heat and pressure upper bounds hold.
>
> **Proof.** T-A bounds each trace by $d_z$ times the unit trace. Thus the fixed-time bound is available for $W_n(b_*)$. Apply PR10 T-C step 2 with this bound in place of its step 1, using T-B (3) and the full even schedule. Fixed weights cost a constant in the logarithm. Use the limit formula for $u(T)$ in step 2.
>
> **⟨2⟩QED.** The positive energy exists.
>
> **Proof.** Choose $b_0\in(0,1)$ so $\mathcal D e^{-Kb_0}>1$. By (S2), $W_n(b_0)$ exceeds one by a fixed amount. Contributions from energies above $B$ total at most $e^{-b_0 B/2}W_n(b_0/2)$, uniformly small for large enough fixed $B$ by ⟨2⟩1. The ground contributes exactly one. Use the joint gap.

**⟨1⟩4.** For some $a_*>0$, $a_n\ge a_*$ eventually.

**Proof.** For $b>1$, $W_n(b)\le1+e^{-(b-1)g}W_n(1)$. Choose $b$ large enough to bound this by $\sqrt{\mathcal D}$. Apply (S2) and $u\ge0$.

**⟨1⟩5.** Suppose towards a contradiction that $T_j\to\infty$ with $T_j u(T_j)\to0$. Let $m_j$ be a nearest multiple of four to $T_j$. For $s\in[1,2]$ put
$$
 x_{i,j}(s)=\big(e^{-fsT_j}r_i(sT_j)\big)^{m_j},\qquad
 H_{j,l}(s)=\sum_i x_{i,j}(s)^l
   =\mathcal D^{-1} e^{b_{j,l}(s)a_{lm_j}} W_{lm_j}(b_{j,l}(s)),\qquad
 b_{j,l}(s)=sT_j/(lm_j).
$$
For each fixed integer $l\ge1$, one has $\limsup_j\sup_s H_{j,l}(s)\le C_2$ with the **same** finite $C_2$ for all $l$. Also $\sup_s\sum_i x_{i,j}(s)^{1/2}$ stays bounded.

> **⟨2⟩1.** The bounds at power one and at power one half hold directly.
>
> **Proof.** At $l=1$ the physical aspect stays in a compact subinterval of $(0,\infty)$. Use step 3 and monotonicity of $W$. For the half power use the identical argument at circumference $m_j/2$.
>
> **⟨2⟩QED.** The bound with no growth in $l$ holds in the displayed order of limits.
>
> **Proof.** By step 2, $1\le x_{1,j}(s)=e^{m_j u(sT_j)}\le e^{m_j u(T_j)}\to1$ uniformly. Bound $H_{j,l}\le x_{1,j}^{l-1}H_{j,1}$ and take the upper limit in $j$ at each fixed $l$. In particular the physical sums on the right defining $H_{j,l}$ have upper limits bounded by $\mathcal D e^{3K}C_2$ independently of $l$. The generic small-time heat bound alone would lose an exponential in $l$.

**⟨1⟩6.** There are three consecutive points $s_-,s_0,s_+$ of a fixed equally spaced finite grid in $[1,2]$, a common integer $h\ge1$ and a further sequence in $j$ such that
$$
       \lim_j H_{j,l}(s_\nu)=h+O(e^{-c' l})
                \qquad(\nu=-,0,+)
$$
for a fixed $c'>0$ as $l\to\infty$.

> **⟨2⟩1.** On any fixed finite grid extract simultaneous coordinatewise limits $x_i(s)$. Every fixed power sum converges and equals $h_s+O_s(e^{-c_s l})$ for some integer $1\le h_s\le C_2$ and some $c_s>0$.
>
> **Proof.** Step 5 gives $x_{i,j}(s)\le C i^{-2}$ and $x_1(s)=1$. Sum by domination for each $l$. Count entries equal to one. The next is strictly below one, so its $(l-1)$st power times the first power sum bounds the remainder. For a zero remainder any positive $c_s$ works.
>
> **⟨2⟩2.** The integers $h_s$ are nonincreasing on that grid.
>
> **Proof.** If $s<t$ then $H_{j,l}(t)\le e^{3K/l}H_{j,l}(s)$ by monotonicity of the physical $W_{lm_j}$ and $|a_{lm_j}|\le K$. Take first $j$ and then $l$ to infinity.
>
> **⟨2⟩QED.** A triple with the stated property exists.
>
> **Proof.** Choose more than $2\lceil C_2\rceil$ equally spaced points. A constant run of length at least three exists by ⟨2⟩2. Use ⟨2⟩1 on that triple.

**⟨1⟩7.** For these points and fixed $l$,
$$
 \liminf_j\left[ H_{j,l}(s_-)H_{j,l}(s_+)-H_{j,l}(s_0)^2\right]
                        \ge c'' l^{-2}
$$
with $c''>0$ independent of $l$.

**Proof.** Write $b=b_{j,l}(s_0)$, $d=b_{j,l}(s_+)-b$ and expand $W(b-d)W(b+d)-W(b)^2$ at size $lm_j$ over ordered pairs of levels $E_i,E_k$. After pairing the two orders the multiplier of $d_i d_k e^{-b(E_i+E_k)}$ is $\cosh(d(E_i-E_k))-1\ge0$, with $d_i$ the level's sector weight. Retain the unit zero and the energy of step 3 in both orders. Their contribution is at least $e^{-3B}g^2d^2$, since $b\le3$, weights are at least one and $\cosh x-1\ge x^2/2$. Restoring $H$ multiplies the difference by $\mathcal D^{-2} e^{2ba_{lm_j}}\ge \mathcal D^{-2}e^{-6K}$. The grid spacing is fixed, so $d$ is at least half that spacing divided by $l$ for large $j$. This unnormalised argument also avoids any denominator in the curvature estimate.

**⟨1⟩QED.** The upper and lower bounds of S1 hold.

**Proof.** Steps 6–7 contradict one another as $l\to\infty$ after the stated extraction in $j$. Thus $\liminf_{T\to\infty}Tu(T)>0$. Use (S2) and $W_n(b)\le \mathcal D^2\operatorname{Tr}e^{-bD_{1,n}}$ by T-A and the centre dimension identity used in [PR59 §3](../order-quantization.md). This gives (S1). A finite-dimensional nonnegative limiting heat has bounded trace as $b\downarrow0$, contradicting (S1) taken first at every fixed $b$. Steps 1–4 give the other assertions.

**Scope.** The contradiction controls the free energy in the spatial direction using a single positive bounded joint level. It does not isolate a particular nonunit puncture, determine a velocity or force a nonzero matrix element of any one mark. In particular it leaves the two independent physical issues in PR14 and PR15 untouched.

## 2. A transfer with growing time on the full even schedule

**Goal.** We want to apply the next spatial and temporal contraction to the actual preceding tensor. We also want a local reflected Hamiltonian for the next scale. We compute both and compare their physical actions. The tensor is contracted with its old internal projections in place. The Hamiltonian is compressed at the generator level.

**Inputs.** Use PR10 §1 (R) with the orientation, scales and even schedule of §1 here. Unless explicitly required, **omit both spectral assumptions** in §1. Use [A1–A2](../../annulus-lattice.md) on every recut, [A24 §§1,5](../../turned-strip.md) on turns and [A52 §1](../../turned-ring.md) with the first-row weights of [A60 §1](../../cup-pressure.md) on the torus. All traces with a subscript $\mathbf d$ sum the ordinary puncture traces with weights $d_z$, each at least one. All other traces and Schatten norms sum one copy per simple central label unless restricted. Take a fixed even $q_0\ge2$ large enough for PR10 at all even $m\ge4q_0$, and large enough that $c^{q_0}$ contains every simple, where $c=uu$ in the recut putting $B$ on a cell and $A$ between cells. Such a choice uses generation and unit padding. Write $H_m=-L_m$, $e_m=-\Lambda_m$, $D_m=m(H_m-e_m)$ on every puncture. Use $J\ge1$ bounding the norms of $A,B$.

Fix an upper working size $n$ even, a starting microscopic duration $h>0$, and an accuracy exponent $P\ge20$. Constants can depend on fixed data, $P$ and a compact subinterval of $(0,\infty)$ containing $h$. No rate constant depends on depth. Set
$$
 q_j=3^j q_0,\qquad t_j=3^j h,\qquad
 I_j=[q_j,3q_j]\cap2\mathbb Z,\qquad
 b=\max\{j:4q_j\le n\}.
$$
At level $j=0,\dots,b$ allow any cyclic list of at least four widths $x_i\in I_j$ with total $m\le n$. Every $x\in I_{j+1}$ can be written $x=2y+z$ with $y,z\in I_j$. Fix the least eligible $y$. One may tile the chosen $n$ by four widths at level $b$. Indeed the sets $2y+I_j$ cover the interval of even widths from $3q_j$ through $9q_j$, since consecutive left endpoints differ by four and $2q_j\ge4$. Sums of four widths cover the corresponding fourfold interval. This schedule imposes no divisibility by a growing power.

Use the following two hypotheses only where indicated.

* (H) is the bounded original unit heat at one aspect in §1. By that section's step 3 / ⟨2⟩1 and T-A, it bounds the joint trace on compact positive aspects. Neither the gap nor the second cylinder test is used for this implication.
* (G) is the simple uniform joint gap of §1.

**Output S2, proved in §§3–8.** Each scale has finite tensors
$$
        C_{j,x}: U_{j,x} V_j\longrightarrow V_j U_{j,x}
                    \qquad(x\in I_j).
$$
The time side $V_j$ is common to all widths. The bottom and top physical object $U_{j,x}$ has a specified real isometry into $c^x$. The step contracts a three by three rectangle of old tensors using widths $y,z,y$ and times $t_j,t_j,t_j$, then compresses opposite sides. The choice of every isometry is given below. It uses finite data, $n,P,h$ and, for calibration, four-copy cylinders and the unit ground energies at the corresponding shorter sizes. There is no supplied list of continuum levels or fitted clock.

1. The physical transfer is positive semidefinite for every allowed cyclic list. Each spatial column on any positive integer number of time slots is positive semidefinite. Positivity means the reflected cut forms with adjoint coupons. Different positive columns have no asserted positivity of their ordered product. The common physical subtraction is the original $e_m$.
2. On the full ring let $S$ be the product inclusion, $P_S=SS^*$, $T$ the physical transfer normalised by $e^{t_j e_m}$ and $B=S T S^*$ its extension by zero. Write $\tau=t_j/m$, $w=K_0\log^2 n$, $\Lambda=m w/8$, $E=1_{[0,\Lambda]}(D_m)$ and $Z_m(s)=\operatorname{Tr}e^{-sD_m}$. Uniformly for every allowed list,
$$
\begin{split}
 \|(1-P_S)E\|&\le n^{-P},\\
 \|B-(E e^{-\tau D_m} E\oplus F)\|&=O(n^{2-P}),\qquad
      0\le F\le e^{-\tau\Lambda}1_{E^\perp},\\
 \|B\|_p &\le e^{O(n^{2-P})} Z_m(p\tau)^{1/p}\qquad (1\le p\le\infty).
\end{split}                                                       \tag{S3}
$$
The last comparison uses one for the heat norm at infinity. Arbitrary precision in inverse powers is obtained by increasing $P$. The second bound by itself is insufficient in growing rank.
3. On the same $U$ sites there is a second, canonical family, the full semigroup with generator $D'=S^*D_m S$. Its unscaled interaction has only internal and nearest-neighbour terms. In homogeneous blocks its strip heat passes A24 §5 at every block cut for reflected strips. This uses a real compression of the generator, with no turn claim for $\log T$. The prescription composes at every step. Real times for $D'$ and the original $D_m$ agree asymptotically on the indicated band, including the full output.
4. Under (H) the categorical dimension of **each** boundary at **every** level is at most $\exp(O(\sqrt n\log n))$. At fixed positive aspects $\beta\ge\tau$ the lifted $T^{\beta/\tau}$ and the lifted canonical semigroup at $\beta$ approximate $e^{-\beta D_m}$ in trace norm on the whole joint system for $m$ comparable to $n$. The comparison includes fixed ordered marked products with heat spacings as specified in §8. There is a corresponding comparison of the lifted spatial half-cylinder matrices at integer periods, including their internal projections. (H) also supplies subsequential compact heat extractions. Adding (G) rules out finite-dimensional unit limits by S1.
5. The final row at size $n$ has $\tau\in(h/(12q_0),h/(4q_0)]$. Any desired fixed positive aspect $\beta$ is reached by $k$ whole final rows by taking $h=\beta n/(k3^b)$, for example $k=3$. This ranges over a fixed compact interval. One can instead hold $h$ fixed and use spectral powers for $\beta\ge\tau$, or an earlier level where $\tau\le\beta$. Only whole periods are used in diagram identities. To recover local actions as nets, use growing blocks with $q_j/n\to0$, not four macroscopic blocks.

**Limits of S2.** Without (H) the dimension estimate in part 4 is replaced by the measured bound in §6, which may be large. The iteration can then keep an entire side. No bounded local dimension, constant microscopic interaction after return to the smaller circumference, rotation symmetry identifying the two side types or scale-invariant tensor is inferred. The first mesh is internal to the construction of one starting tensor at width $h$. Its resolution and both rank choices may depend on $n$. A fixed $n$ run is finite.

## 3. Initial transfer at a fixed microscopic width

A fine mesh is convenient to make this part independent of the proposed logarithm estimate in [wilson.md](wilson.md). Here the mesh can be forgotten once the initial finite tensors have been formed.

**Inputs.** Use S2. Put $s=\lceil n^{P+8}\rceil$, $\eta=h/(2s)$, $r=\lceil(P+8)\log_2 n\rceil$, $X=uu$, $K=S_u(A)$ in the notation of A24, $M=K^{1/2}$. The symbol $S_u$ denotes the quarter turn here. A mesh slot is $1\oplus X$ with a vacancy and one possible event. Use
$$
 U=[R,\sqrt\eta\,M],\quad
 a=(R^*\otimes1_u)(1_u\otimes M):uX\to u,\quad
 d=(M\otimes1_u)(1_u\otimes R):u\to Xu .
$$
A column slot propagates by $e^{\eta B/2}$ on $c$, applies $\sqrt\eta\,d$ on the first strand for occupied left output and $\sqrt\eta\,a$ on the last for occupied right input, identities for vacancies, and propagates by $e^{\eta B/2}$ again. Stack two consecutive halves of $s$ slots each in chronological order. Keep the subobject $V_0\subset(1\oplus X)^{2s}$ of at most $r$ occupied slots **per half**, retaining every such tuple and every event object. Apply this isometry at the open right and its adjoint at the open left. Group $x$ of the resulting columns, contracting intervening $V_0$ sides, for $x\in I_0$. Here $U_{0,x}=c^x$.

**Output S3.** The two transfer positivities hold at this level. At any even $4q_0\le m\le n$ the normalized starting row satisfies
$$
 \|B-e^{-(h/m)D_m}\|=O(n^{-P-2}),\qquad
 \|B\|_p\le e^{O(n^{-P-2})} Z_m(ph/m)^{1/p}\quad(1\le p\le\infty).
                                                                    \tag{S4}
$$
One has $\log d_{V_0}=O(\log^2 n)$.

**⟨1⟩1.** With all time records retained the normalized slot row is
$$
 C=e^{\eta e_m}e^{\eta\sum B_i/2}
                 \prod_i(1+\eta A_i)e^{\eta\sum B_i/2}.
$$
It is strictly positive eventually and
$\|\log C+(\eta/m)D_m\|\le C_0 \eta^2 m^2$.

**Proof.** Contract the event line. The occupied term gives $(a\otimes1)(1\otimes d)=S_u^{-1}(K)=A$ by A24 §1 step 1. The two incident maps on a column act on distinct strands. The closing edge uses the same identity by A1 and A52 §1 step 2 with the actual half-braiding. Every middle factor is positive for $\eta J<1$. Since $|\eta e_m|\le2\eta Jm$ and $\eta Jm\to0$, expanding all factors at zero gives $C=1-(\eta/m)D_m+O(\eta^2 m^2)$ in norm. The sum of norms at orders at least two is dominated by that tail of $e^{6\eta Jm}$. The logarithm series at identity gives the bound.

**⟨1⟩2.** The slot column has the two reflection identities. A physical time reflection takes adjoints and reverses the order of the history slots. A spatial reflection takes adjoints in the turned reading and the bar $Y\mapsto(Y^\vee)^*$ on the physical word, with the nested symmetric cups. Both hold before closing with a seam.

> **⟨2⟩1.** The physical reflection identity holds on the open tensor.
>
> **Proof.** [PR20 §1 step 4](../cut-bonds.md) gives $S_u(L)^*=S_u^{-1}(L^*)$ and $S_u^2(L)=L^\vee$. Consequently $A^\vee=A$, $B^\vee=B$, $K^\vee=K$, $M^\vee=M$. With $R_X=(1_u\otimes R\otimes1_u)R$, sliding $M$ by A1 (T) and cancelling the next zigzag gives
> $$
> (1_u\otimes R_X^*)(a^*\otimes1_X)=a,\qquad
> (1_X\otimes d^*)(R_X\otimes1_u)=d.
> $$
> The two equal half-propagators are self-adjoint. Adjunction exchanges their order. For a stack the dual of the ordered slot word reverses order, including the positions of its vacancy summands.
>
> **⟨2⟩2.** In the turned reading the right slot gives $U$, the left slot $U^*$, and the intervening shifted gates are Hermitian.
>
> **Proof.** For $Z=1,X$ the right map is $(R^*\otimes1)(1\otimes U_Z):uZ\to u$ and the left is $(U_Z^*\otimes1)(1\otimes R):u\to Zu$. Undo the cap and cup by the zigzags. Each $B$ propagation turns by $S_u$, Hermitian by the identities in ⟨2⟩1 and $B^\vee=B$. The two incident halves occur on adjacent turned pairs between consecutive event levels. This is the shifted matching of PR10 T-A step 2. At an open end leave the two half gates open, with the bar on an inserted physical coupon by A1 (T). At a time closure the two halves join to $e^{\eta B}$, by recutting one strand and back at the seam. Equivalently a stack of $a_0$ slots around time before exterior projections is $(U^{\otimes a_0})^*\mathsf B U^{\otimes a_0}$, where $\mathsf B$ is the shifted matching of $S_u(e^{\eta B})$. The recut uses the unitary crossing of the spatial puncture. This verifies the adjoint without using equality of spectral traces.
>
> **⟨2⟩QED.** The projections to at most $r$ events preserve both adjoint identities.
>
> **Proof.** They are self-adjoint and invariant under slot reversal. Under both closures A52 §1 step 1 applies to the actual reflected band. In particular a spatial column of one fine cell is Hermitian at any integer number of periods with these projections on the two open history boundaries. A grouped column is an even power of this same matrix, hence positive.

**⟨1⟩3.** The restricted physical row is positive.

**Proof.** The slot records are projected independently at *every* fine spatial interface before grouping. On the physical ring each restricted half of duration $h/2$ is Hermitian by step 2. The physical row is the square of the Hermitian half row, including at the seam. Step 2 still holds, with the two exposed histories in chronological order, so the even grouping is positive in the other direction as well.

**⟨1⟩4.** For $1\le p\le\infty$ deleting the excess records on a half row costs at most $O(n^{-P-3})\|C^s\|_p$ in Schatten norm.

> **⟨2⟩1.** Mark any $l$ edges with complex variables $z_i$ of modulus two, one multiplier for each event at that edge throughout the half row. If $C(z)$ is the marked slot,
> $$
>          \|C(z)^s\|_p\le e^{C_1 h l}\|C^s\|_p.
> $$
>
> **Proof.** In the middle matching of step 1 replace the marked factors by $1+\eta z_i A_i$. The unmarked matching is positive and the ratios commute with it. The product $X(z)$ of ratios has norm at most $e^{C_1\eta l}$ since $\eta J\le1/2$. Thus $C(z)=W^* X(z) W$ with $W^*W=C$, using the unmarked positive matching square root, half propagator and half scalar. Use Schatten Hölder as in [R38 §1 step 1](../../cup-energy-inequality.md) with exponent $2ps$ on each of the $2s$ copies of $W,W^*$, and operator norm on $X(z)$. This gives the bound since $\|W\|_{2ps}^{2s}=\|C^s\|_p$.
>
> **⟨2⟩2.** Requiring counts above $r$ on the $l$ selected edges costs at most $(2^{-r}e^{C_1 h})^l\|C^s\|_p$.
>
> **Proof.** The marked row is a polynomial in the $l$ variables. Extract each coefficient at exponents $k_i$ by integrating over their circles, with cost $\prod_i2^{-k_i}$ times the bound of ⟨2⟩1. Sum the geometric tails. These coefficients include the actual temporal ordering and no additional projections inside a slot.
>
> **⟨2⟩QED.** Apply inclusion and exclusion over the $m$ edges.
>
> **Proof.** The bound on the difference divided by $\|C^s\|_p$ is $(1+2^{-r}e^{C_1h})^m-1=O(n^{-P-3})$ uniformly in $p$.

**⟨1⟩QED.** The starting tensors satisfy (S4) and the side bound.

**Proof.** Step 1, applied over $2s$ slots, gives a logarithmic error $O(n^2/s)$ for the unrestricted full period. Min–max bounds all Schatten norms by the stated heat norms times $e^{O(n^2/s)}$. For the operator difference integrate the derivative along the two complementary exponential times, using $-D_m\le0$. Use step 4 with exponent $2p$, Hölder and the difference of the two squared rows to obtain (S4) for the restricted period. The two half-sides together have dimension bounded by $[(r+1)(1+s d_X)^r]^2$. Steps 2–3 give both transfer positivities.


## 4. Physical sides and the canonical Hamiltonian

**Inputs.** Start with §3. Given $U_{j,x}$ and its inclusion into $c^x$, let $B_{j,x}$ denote the compression of the original **open Hamiltonian** on $x$ cells. Write $A_{j;x,y}$ for the compression on $U_{j,x}U_{j,y}$ of the single original edge $-A$ between them. Thus these signs are for $H$ and $B_{0,x}$ includes internal edges. On every $x\in I_j$, $j<b$, take
$$
 v_{j,x}:Z_{j,x}\to U_{j,x},\qquad
 v_{j,x}v_{j,x}^*=1_{(-\infty,\min B_{j,x}+w]}(B_{j,x}),\qquad
 w=K_0\log^2 n .
$$
Here and below the source is the corresponding subobject. For $x=2y+z\in I_{j+1}$ use
$$
 U_{j+1,x}=Z_{j,y}\, U_{j,z}\, Z_{j,y},\qquad
 I_{j+1,x}=v_{j,y}\otimes 1_{U_{j,z}}\otimes v_{j,y}.
                                                                    \tag{S5}
$$
Compose with the three old inclusions. This specifies $B,A$ recursively by joining child open Hamiltonians with their two inner edges and compressing. The central child is uncut at this step.

**Output S4.** For definiteness set $c_0=1/[100J(q_0+1)]$, $M_*=3P+20$ and $K_0=16(M_*+3)/c_0$. With this choice or larger $K_0$, for all sufficiently large $n$ all these physical inclusions are real in the bar convention of §3. At each level the first line of (S3) holds, also if the projection is applied on just a subset of the blocks. At a transition the same bound holds on the low band of the current compressed Hamiltonian with $[0,\Lambda]$ replaced by $[0,4\Lambda]$. The canonical generators compose by compression, have the strip positivity in S2 and obey
$$
 \|(S e^{itD'}S^*-e^{itD_m})E\|\le (1+4Jm^2|t|) n^{-P}
                  \quad(t\in\mathbb R).                            \tag{S6}
$$
One can replace both real-time groups by their heat semigroups for nonnegative times with the same bound. Under (H), $\log d_{U_{j,x}}=O(\sqrt{q_j}\log n)$.

**⟨1⟩1.** The bar and compression rules hold at all levels. The shifted operators after compression are nonnegative, with norm at most $4Jm^2$.

**Proof.** Each open sum is fixed by the bar, since it is a palindrome of types, and $B^\vee=B$, $A^\vee=A$ by §3. The projection of a bar-invariant self-adjoint operator is fixed by transpose. For such a projection $P$ on a symmetric object restrict the cup by $P\otimes P$ and view it on the subobject. Slide $P=P^\vee$ across each bend by A1 (T). Both zigzags give $P$, and both traces are the ambient restrictions by A1 (P). This is a common symmetric standard cup and the inclusion is real. Use the same rule with the middle child unchanged. Tensor interchange gives exactly the compressed sums including the natural recut at the closing edge. Norm and positivity follow from compression of $D_m\ge0$ and $\|H_m\|\le2Jm$.

**⟨1⟩2.** In $U_{j,x}$ and its retained subobject every simple has an eigen-copy of open energy at most $\min B_{j,x}+C(j+1)$ for a fixed $C$.

**Proof.** All initial widths are fixed and have full support. For a parent choose the lowest copies on the two outer children, of simple labels $a,d$. For a desired simple $b'$ choose a simple $z'$ in $\bar a b'\bar d$. Rigidity gives $b'\subset a z'd$. Use the indicated low copy for $z'$ on the central child. The two linking interactions together cost at most $2J$, and the parent minimum is at least the sum of child minima minus $2J$. The allowance therefore grows by at most $4J$ per step. Since $j\le\log_3 n$, the width $w$ eventually retains each such lowest copy.

**⟨1⟩3.** For $s_0=c_0/(1+\log_3 n)$ with $c_0>0$ small enough,
$$
 \max_{x,y\in I_j,\ |u|\le s_0}
 \| e^{uL} A_{j;x,y} e^{-uL}\|\le2J,\qquad
 L=B_{j,x}\otimes1+1\otimes B_{j,y}.
$$

**Proof.** Denote the left side by $h_j$. Initially $h_0\le J e^{C_0 s_0}$ with $C_0=24Jq_0$ since $\|B_{0,x}\|\le6Jq_0$. To pass to a pair of parents use the six children, first restricted on the four outer constituent sites as in (S5). These restrictions commute with the corresponding open child operators, so each interaction conjugated by the sum $F$ of the six restricted child operators still has norm at most $h_j$. The new $L$ is $F+V$ with four internal edges. For $E(u)=e^{u(F+V)}e^{-uF}$ one has $E'=E e^{uF}V e^{-uF}$. The inverse has the corresponding negative left equation. Hence each norm is at most $e^{4s_0h_j}$. Conjugate the remaining middle edge and use both bounds. This gives $h_{j+1}\le h_j e^{8s_0h_j}$. Induct with $C_0s_0+16Jj s_0\le\log 2$.

**⟨1⟩4.** Fix any $M>0$. With $K_0$ sufficiently large and $A'=S^* D_m S$ on the current list, any product of the selected single-site projections at this level, denoted by $P$, satisfies
$$
                  \|(1-P)1_{[0,4\Lambda]}(A')\|\le n^{-M}.
                                                                    \tag{S7}
$$

> **⟨2⟩1.** Delete the two edges meeting a chosen block in the current unscaled Hamiltonian $H'=G+V$. Then $\|e^{s_0 G}e^{-s_0 H'}\|\le C'$ uniformly.
>
> **Proof.** For $F$ the sum of all internal terms, each edge $L_i(u)=e^{uF}A_i e^{-uF}$ has norm at most $2J$ by step 3. Write $Y(u)=e^{uG}e^{-uF}$, so $Y'=Y\sum_{\rm kept}L_i(u)$. To bound $e^{uG}V e^{-uG}$ use $Y(u)XY(u)^{-1}$ for one deleted $X=L_i(u)$ held fixed. Integrate the derivative of $Y(v)XY(v)^{-1}$ from zero to $u$. Each iteration gives a nested commutator with one kept edge at its own earlier time. Before commutator number $a$ the support has length at most $a+1$, so at most $a+2$ edges can intersect it by A1–A2, including across the seam. The order-$k$ sum is bounded by $2J(4Js_0)^k(k+2)!/(2k!)$. At finite volume the integral series is exact by bounded matrix iteration. The chosen $c_0$ gives $4Js_0<1/2$. This gives a uniform bound after summation. The equation for $e^{uG}e^{-uH'}$ has left coefficient $-e^{uG}V e^{-uG}$. Integrate it.
>
> **⟨2⟩2.** On the discarded part of the site,
> $G\ge e_m+w-C(j+1)-2J$.
>
> **Proof.** Resolve this site's open operator into simple eigen-copies, which reduce $G$. On each discarded copy replace the label by its low copy of the same simple from step 2. This partial isometry leaves the complement operator unchanged by disjointness and naturality of the crossing. The decrease of open energy is at least $w-C(j+1)$. On the replacement use $G\ge e_m-2J$ by step 1.
>
> **⟨2⟩QED.** The product leakage obeys (S7).
>
> **Proof.** Insert $e^{-s_0G}(e^{s_0G}e^{-s_0H'})e^{s_0H'}$ between the chosen discarded projection and the stated band. The last norm on the band is at most $e^{s_0(e_m+w/2)}$. The first factor commutes with the discarded projection. The resulting bound is $C'e^{-s_0(w/2-C(j+1)-2J)}$. Sum over at most $n$ sites. Since $s_0\ge c_0/(2\log n)$ and $w/2-C(j+1)-2J\ge w/4$ eventually, $K_0\ge16(M+3)/c_0$ suffices.

**⟨1⟩5.** The leakage from the original band remains at most $n^{-P}$ after all preceding levels.

> **⟨2⟩1.** For any one transition put $A'=S^*D_m S$, $V$ the product inclusion of the new level, $B'=V^*A'V$, $P=VV^*$, $E'=1_{[0,4\Lambda]}(A')$, $X=E'V$ and $\epsilon=n^{-M}$. One has
> $$
> \|A'X-X B'\|\le\epsilon\|A'\|,\qquad
> \|(1-E')V1_{[0,2\Lambda]}(B')\|^2
>                         \le\epsilon\|A'\|/(2\Lambda).
> $$
>
> **Proof.** The first residual is $E'(1-P)A' V$ by (S7). For $Y=1_{[0,2\Lambda]}(B')$, $T=(1-E')VY$, expand $YB'Y-YX^*A'XY$ to get
> $$
>    4\Lambda T^*T\le T^*A'T=T^*T B'Y-YX^*(A'X-X B')Y .
> $$
> Take norms using $\|B'Y\|\le2\Lambda$.
>
> **⟨2⟩2.** For every $t>0$,
> $$
> \|e^{-tA'}-Ve^{-tB'}V^*\|
>       \le 2\epsilon(1+t\|A'\|)+e^{-4t\Lambda}
>                +e^{-2t\Lambda}+\epsilon\|A'\|/(2\Lambda).
> $$
>
> **Proof.** Multiply the difference on the left by $E'$ and use $E'(1-P)$ and the heat integral for the residual in ⟨2⟩1. This costs $\epsilon(1+t\|A'\|)$. Use its adjoint for right multiplication. On both complements the first heat has norm at most $e^{-4t\Lambda}$, and the second is bounded by splitting at $2\Lambda$ in $B'$ and using ⟨2⟩1 on both sides.
>
> **⟨2⟩QED.** Take $M=3P+20$ and telescope.
>
> **Proof.** Lift each difference by its current $S$. Use $t=(P+4)\log n/\Lambda$, $\|A'\|\le4Jn^2$ and at most $\log_3 n$ steps. Left multiplication by the complement of the final range kills the final lifted heat. Invert the initial heat on $E$ at cost $n^{P+4}$. The bound is eventually at most $n^{-P}$. A projection on only a subset has larger range. This proof includes nonuniform lists by descending along their specified children.

**⟨1⟩6.** The canonical compressed generator gives (S6) and passes the stated strip test.

**Proof.** For the unitary comparison the residual of $S^*E$ is $-S^*D_m(1-P_S)E$, of norm at most $4Jm^2 n^{-P}$. Integrate the two-time intertwining derivative and include the error at zero from step 5. Contractivity gives the heat version. At any homogeneous block cut in a reflected open strip the middle original edge has positive heat-sign turn by A24 §1 padding and $S_u(A)\ge0$. If $v$ is the inclusion of the whole new half-strip into the old half-strip, the turn after real product compression is $(v\otimes v)^* S_{\rm old}(\cdot)(v\otimes v)$, by (T) moving the two bent legs, since $v^\vee=v^*$. Hence the turned middle edge is positive. Left and right internal sums are mirror images. Their turns are adjoints with at least one incident cup, so their complementary compression vanishes by A24 §§1,5. A scalar has this same property. Apply A24 §5 to the entire strip. This also applies to nonuniform strips paired in mirror order. No reflection is asserted at a non-reflected environment.

**⟨1⟩7.** Under (H),
$\log d_{Z_{j,x}}\le C\sqrt{x(w+1)}$ for every $j<b$ and $x\in I_j$.

> **⟨2⟩1.** If $\hat a_x$ is the least original open energy on $c^x$, then $\min B_{j,x}\le\hat a_x+2J+1$.
>
> **Proof.** The list of four copies has $4x\le n$ since $x\le q_{j+1}$. On it the normalized projection of the original ground onto the current space has energy at most $e_{4x}+1$ by step 5 and $\|H_{4x}\|\le 8Jx$. Its energy is at least $4\min B_{j,x}-4J$. The product of four original open minima acts nontrivially somewhere in the joint ring by the faithful dimension-weighted trace of A60 §1 steps 2–3. Thus $e_{4x}\le4\hat a_x+4J$ by PR10 T-A and the four closing edge costs.
>
> **⟨2⟩QED.** Each retained eigen-copy has open mean at most $\hat a_x+w+2J+1$ by ⟨2⟩1.
>
> **Proof.** Append a fixed even number of cells containing every simple. For each eigen-copy of label $a$ use a fixed complementary $\bar a$ copy and a normalized cup to obtain orthogonal unit-ring vectors of enlarged length $l=x+O(1)$. The omitted terms have total norm at most a fixed constant and the enlarged minimum is at least $\hat a_x-C$. Thus every scaled mean is at most $l(w+C')$. Vector Jensen on the exponential and the unit heat bound of §1 step 3 / ⟨2⟩1 give
> $$
> d_{Z_{j,x}}\le (\max_a d_a)\exp(C/s+s l(w+C')) .
> $$
> Choose $s=(l(w+C'+1))^{-1/2}$. Fixed short lengths can be absorbed in the bound. The appended ring is only used in this estimate and is not an input to the algorithm.

**⟨1⟩QED.** The physical assertions hold.

**Proof.** The central child in (S5) gives one previous $U$ dimension and the two other children give two $Z$ dimensions. Summing the logarithmic bounds of step 7 over the geometric widths gives $O(\sqrt{q_j}\log n)$ under (H). Steps 1–6 give the remaining claims with no heat assumption.


## 5. Compressing a single time side using a small spatial cylinder

**Inputs.** Let $U,V$ be nonzero finite symmetric objects, $C:UV\to VU$ a column tensor with the reflection identities of §3. Form its spatial transfer $R$ around **two** time slots on $\bigoplus_a\operatorname{Hom}(Fa,VV)$, permitting any positive scalar multiple. Assume $R=R^*$. Put
$$
      L\ge1+\operatorname{Tr}_{\mathbf d}|R|^4,\qquad 0<\eta<1 .
$$
Use the actual seam throughout. Here $a$ labels a simple central puncture. The letter $R$ in §§5–7 denotes a spatial transfer, not the cup.

**Output S5.** Using only these finite tensors there is a projection $\Pi$ in $\operatorname{End}(V)$ invariant under the transpose for the specified time-reversal cup, with
$$
 \log(1+d_{\operatorname{ran}\Pi})
       \le C_1\big(1+\log d_U+\log L+\log(1/\eta)\big) ,
                                                                    \tag{S8}
$$
such that for $Q$ either $(1-\Pi)\otimes1$ or $1\otimes(1-\Pi)$ acting on the two slots by postcomposition,
$$
             \|Q R^4\|_{2,\mathbf d}\le\eta,\qquad
             \|Q R\|,\ \|R Q\|\le\eta^{1/4}.                        \tag{S9}
$$
In a finite list of such transfers with common $V$ take the join of the projections. This adds at most the logarithm of the list length in (S8). The statement concerns one slot on one shore, rather than a global spectral projection of the two-slot circle.

**⟨1⟩1.** Resolve $V$ as $\bigoplus_{u} H_u\otimes u$ with ordinary multiplicity spaces $H_u$. Each component of $R^4$ at fixed simple labels, fixed multiplicity indices of the two seam fusion spaces and fixed puncture, is a vector
$$
           X\in A\otimes B\otimes C'\otimes D
$$
with $A=H_u,B=H_v,C'=\overline{H_{u'}},D=\overline{H_{v'}}$. It has trace norm at most $L$ when read as a matrix at $AB\mid C'D$. Its matrix rank at $AC'\mid BD$ is at most $d_0=C_2 d_U^8$.

> **⟨2⟩1.** The trace norm statement holds.
>
> **Proof.** The output seam spaces are $\operatorname{Hom}(Fa,uv)$, with the analogous inputs. Use fixed orthonormal bases in the A1 trace norm on vector spaces. A component is an ordinary rectangular matrix cut from $R_a^4$ by isometries on both sides. Its trace norm is bounded by the trace norm of $R_a^4$, at most $L$. The number of these components depends only on the category.
>
> **⟨2⟩2.** The second rank is bounded independently of $d_V$.
>
> **Proof.** Cut the four-column cylinder at the two times separating its slots. With all exterior simple labels fixed, the lower strip entries at the two multiplicity indices of $A,C'$ form morphisms in $\operatorname{Hom}(U^4 u',u U^4)$. The upper entries use $\operatorname{Hom}(U^4 v',v U^4)$. The remaining operations are a fixed bilinear pairing of these two spaces. This follows by the disk formula A52 §1 step 2, composing the four columns before closing their common side return. The two outside seam vectors and all crossing coupons are fixed. Naturality moves the chosen multiplicity inclusions through the crossing. Thus no free multiplicity of $V$ enters the pairing. Each morphism space has ordinary dimension at most the product of the categorical dimensions of its source and target by bending to the unit. This is at most $C_2 d_U^8$ for $C_2=(\max_u d_u)^2$.
>
> **⟨2⟩QED.** The two cuts have the claimed bounds.
>
> **Proof.** The two assertions follow by applying the two cuts to the same component.

**⟨1⟩2.** For any such vector and $0<\epsilon<1$ there is a projection $\Pi_A$ of rank at most $16 d_0 L^8\epsilon^{-8}$ with $\|(1-\Pi_A)X\|\le\epsilon$.

> **⟨2⟩1.** There are projections $P_{AB}$ and $Q_{AC'}$ of ranks at most $L^2/\delta^2$ and $d_0$ with $\|(1-P_{AB})X\|\le\delta$, $Q_{AC'}X=X$.
>
> **Proof.** For $P$ keep the left singular vectors of the first cut with singular value at least $\delta^2/L$. The sum of the dropped squares is at most $\delta^2$ by step 1. For $Q$ use the entire left range of the second cut.
>
> **⟨2⟩2.** Set $\Pi_A=1_{[\zeta,\infty)}(\operatorname{Tr}_B P_{AB})$, $F=1-\Pi_A$. Then
> $$
>      \|P_{AB}F Q_{AC'}\|\le\sqrt{\zeta d_0}.
> $$
>
> **Proof.** Compute the squared Hilbert–Schmidt norm on $ABC'$ **before** tensoring with the identity on $D$. It equals
> $$
> \operatorname{Tr}_A\!\left[
>       F(\operatorname{Tr}_B P_{AB}) F
>                    (\operatorname{Tr}_{C'} Q_{AC'})\right]\le\zeta d_0 .
> $$
> Use the operator norm bound on this space. Tensoring by identity preserves it.
>
> **⟨2⟩QED.** The error and rank hold.
>
> **Proof.** In $\langle X,F X\rangle$ insert $QX=X$ on the right and replace the left vector by $PX$, at cost at most $L\delta$. Use ⟨2⟩2 to bound the remaining term by $L^2\sqrt{\zeta d_0}$. Take $\delta=\epsilon^2/(2L)$ and $\zeta=\epsilon^4/(4d_0 L^4)$. The rank of $\Pi_A$ is at most $\operatorname{rank}(P)/\zeta$.

**⟨1⟩3.** A single real subobject of $V$ suffices for both output slots and every component.

**Proof.** Use step 2 also for $B$ by interchanging $A,B$ and $C',D$ in the tensor description. Take $\epsilon=\eta/C_3$, with $C_3^2$ at least the sum of the component counts weighted by their puncture dimensions and $C_3\ge1$. In each ordinary $H_u$ take the span of all retained subspaces of that type. Tensor the resulting projections with the simple identities and sum to get $P_0$. Replace this projection by $\Pi=P_0\vee P_0^\vee$ and include the transpose-stable span of one nonzero simple copy if the join vanishes. The transpose here is defined by the **actual** symmetric time-reversal cup on $V$. It is a linear involutive star anti-isomorphism, so preserves projections, their order, joins and categorical traces by A1 (T),(P). Closing the span under it costs at most a factor two. This allows exchange of dual simple blocks and quaternionic multiplicity data. There is no assumption of a simultaneous real eigenbasis for self-dual simple blocks. Use the restricted cup as in §4 step 1. Enlarging the output ranges decreases the squared errors. Summing them gives the first estimate in (S9) and the ranks give (S8).

**⟨1⟩QED.** The remaining estimates hold, also for the common join.

**Proof.** On a unit vector $\xi$ in the range of $Q$, spectral calculus and scalar Jensen give $\|R\xi\|\le\|R^4\xi\|^{1/4}$. The latter fourth-power norm is at most $\eta$ by taking the adjoint of the first estimate in (S9). Use adjoints again. Joins can only reduce the two discarded norms of $R^4$, and their dimensions are bounded by the sum of the individual dimensions.

## 6. The actual recursion and its two reflections

**Inputs.** At level $j<b$ let $R_x$ be the spatial column of $C_{j,x}$ around two old slots, **multiplied by** $e^{t_j e_{4x}/2}$, $x\in I_j$. Thus $4x\le n$. For the bulk estimate one can use $K=8\pi^2J$ in PR10 T-B (3) after increasing the fixed $q_0$ if necessary. Indeed step 4 there with $k=m/2$, weight sum $k/2$ and squared differences at most $\pi^2/k$ gives $|\Lambda_m/m-\Lambda_l/l|\le J\pi^2/k^2$ by the two translated ground expectations, for even $l\ge m$. Pass to the limit. Set
$$
 L_j=1+\max_{x\in I_j}\operatorname{Tr}_{\mathbf d}|R_x|^4,\qquad
 \eta_j=\left[n^{-2P-10}
       e^{-(4Kh/q_0+1)n/q_j}(2+L_j)^{-(n/q_j+4)}\right]^4.
                                                                    \tag{S10}
$$
Take the common projector $\Pi_j$ of S5 for this list and tolerance, and $k_j:W_j\to V_j$ its real inclusion. Define the new time side and inclusion
$$
          V_{j+1}=W_j V_j W_j,\qquad
          K_{j+1}=k_j\otimes 1_{V_j}\otimes k_j .
                                                                    \tag{S11}
$$
Contract the three old columns of types $y,z,y$ across three old time rows, including all their old labels on the interior joins. On the lower and right sides use $I_{j+1,x}$ of (S5) and $K_{j+1}$ of (S11) respectively. Use their adjoints at the upper and left sides. This gives $C_{j+1,x}$. In the vertical direction the tensor factors are chronological as in §3. No old interior projection is erased.

**Output S6.** Both positivities and adjoint identities persist. On a cyclic list of **at least five** old widths, insert $\Pi_j$ on any subset of the old spatial history interfaces during a single old physical row. The resulting normalized row $\widehat T$ differs from its unmodified value $T$ by
$$
               \|\widehat T-T\|_2\le n^{-P-2}.                     \tag{S12}
$$
This holds even in nonuniform lists and at seams. It requires no heat bound.

**⟨1⟩1.** Reflection reverses each new disk to its prescribed adjoint with the same boundary conventions as §3.

**Proof.** The old disk identities hold initially by §3. The two inclusion triples (S5),(S11) are palindromes of real isometries, with identity in the middle. Reversing the direction along a side takes its adjoint via the nested cup, since $v^\vee=v^*$ for each real inclusion. On the other two sides the isometries are paired with adjoints. Reflect every internal old disk and cancel the paired bends by A1 (T). This proves the identities by induction. At any closed cut, including a cut coinciding with the interface between two triples, a moved crossing is natural through the same isometries and the recut on the adjoint is the inverse by A52 §1 step 1. The identities also hold after putting a range projection invariant under the relevant transpose on a selected old interface. No cyclic permutation of the columns of a nonuniform list is required to take a physical time adjoint.

**⟨1⟩2.** The two new transfers are positive semidefinite.

> **⟨2⟩1.** In the physical reading the normalized new transfer equals
> $$
>                         I^* \widehat T\, T\, \widehat T I,
> $$
> with $I$ the tensor product of the new physical inclusions.
>
> **Proof.** At the interfaces **between triples** (S11) puts $\Pi_j$ on both outer time slots and identity on the middle slot. The two interfaces **inside each triple** have identity on all three slots. Thus the modified outer rows are the same old row with these particular projections. Each is Hermitian by step 1. The middle row is positive by induction. The three scalar factors multiply to the required one. This proves positivity on every puncture.
>
> **⟨2⟩2.** In the spatial reading around any integer number of new time slots, the corresponding sandwich is $K^* R'_y R_z R'_y K$ using unnormalized old transfers on three times as many slots and the product $K$ of (S11).
>
> **Proof.** This time (S5) inserts the physical range projection on the outer two columns only at interfaces between time triples. The two outer modified columns are identical Hermitian operators by step 1. The central column has no such modification and is positive by induction, including when there is just one new time slot. Compression by $K$ preserves positivity.
>
> **⟨2⟩QED.** The induction gives reflection positivity at the new cuts.
>
> **Proof.** Start this induction with §3. Factoring either positive transfer as $X^*X$ gives positive reflected forms at the specified new boundaries. This makes no assertion at an interior cut of the new disk.

**⟨1⟩3.** The change in the squared norm pairing of any two old rows, with or without the indicated projections independently, is small.

> **⟨2⟩1.** Write $N$ for the number of columns and $x_i$ for their widths. The weighted physical trace pairing of these normalized rows equals
> $$
>  \mathcal D\exp\!\left[2t_j\left(e_m-\tfrac14\sum_i e_{4x_i}\right)\right]
>  \operatorname{Tr}_{1}\!\left(\prod_i R_{x_i} P_i\right),
>                                                                    \tag{S13}
> $$
> in the corresponding cyclic order, where $P_i$ acts on two old time slots and is identity or $\Pi_j$ on each separately.
>
> **Proof.** Use step 1 on the adjointed row. A52 §1 with A60 §1 turns the weighted physical trace into $\mathcal D$ times the **unit** spatial trace. Each of the two time slices has its own joined projections. They are the same real projections after the reflection. The $R_x$ normalization in (S10) gives the displayed scalar. This proof includes nonuniform types because the closed diagram identity applies to arbitrary coupons.
>
> **⟨2⟩2.** Replacing all $P_i$ in (S13) by identities changes its value by at most
> $$
>       2\mathcal D\,N e^{(4Kh/q_0) N}
>                         \eta_j^{1/4}(2+L_j)^{N}.
> $$
>
> **Proof.** The scalar exponent is bounded in absolute value by $2t_j(K/m+\sum_i K/(16x_i))\le(4Kh/q_0)N$. Telescope individual slots. At a changed interface absorb its discarded projection into the adjacent $R_x$ on one side at cost $\eta_j^{1/4}$ in operator norm by (S9). The other slot projector at that interface commutes with the discarded projection. With at least five columns use four unchanged $R$ factors in Schatten four norm and all the rest in operator norm, each at most $L_j^{1/4}$. All intervening projections are contractions. Use R38 §1 step 1 and sum at most $2N$ changes.
>
> **⟨2⟩QED.** The changed pairings have uniformly small error.
>
> **Proof.** On lists with at least five old columns this bound is $O(n^{-2P-9})$ since $N\le n/q_j$, by (S10).

**⟨1⟩QED.** The squared difference gives (S12).

**Proof.** On lists with at least five old columns (S12) follows by expanding the weighted squared Hilbert–Schmidt difference into four pairings. Their common unmodified value cancels and all weights dominate one. Steps 1–2 hold without the five-column restriction.

**Qualification for (S12).** Only apply (S12) to lists with **at least five old columns**. Every transition producing four or more new cells has at least twelve old cells. The four-copy test (S10) itself uses the actual old row with no new interface modification. The algorithm never needs (S12) at four.


## 7. Iteration, rank and the closed complement

**Inputs.** Use §§2–6. Allow $p=\infty$ in any norm comparison by a limit. Write $T$ for the current normalized physical row on its retained space, $B=S T S^*$ as in S2. All powers with positive exponents vanish at zero.

**Output S7.** All estimates of (S3) hold. The time-side ranks obey
$$
 \log d_{V_{j+1}}\le\log d_{V_j}
     +2\min\left(\log d_{V_j},
 C\left[1+\max_{x\in I_j}\log d_{U_{j,x}}+
 \log n+(n/q_j)\log(2+L_j)\right]\right).                           \tag{S14}
$$
Under (H) the rank bound in S2 follows. At $m$ comparable to $n$ and $\beta$ in any fixed compact positive interval with $\beta\ge\tau$, one has under (H)
$$
 \|B^{\beta/\tau}-e^{-\beta D_m}\|_1+
 \|S e^{-\beta D'}S^*-e^{-\beta D_m}\|_1=O(n^{(4-P)/4}).           \tag{S15}
$$
In particular no family of very numerous small eigenvalues can introduce an extra amount of heat at the stated aspects.

**⟨1⟩1.** The last line of (S3) follows from (S4) and (S12).

**Proof.** Denote the logarithmic excess bound by $u_j\ge0$. At an old list with at least twelve columns the modified outer row in §6 step 2 has Schatten $3p$ norm at most $\|T\|_{3p}+n^{-P-2}$ by (S12), since $3p\ge2$. The reference norm $Z_m(3p\tau)^{1/(3p)}$ is at least one on the joint list. The triple product estimate by Hölder followed by isometric compression permits $u_{j+1}=3u_j+2n^{-P-2}$. Start with $O(n^{-P-2})$ by (S4), use $3^b\le n$, and enlarge to $O(n^{2-P})$. This is an upper bound on the entire spectrum, including states outside any chosen image of a low band.

**⟨1⟩2.** The operator norm comparison in (S3) holds with a positive high-energy block.

> **⟨2⟩1.** The lifted next row is
> $$
>    P_{S'}\widehat B B\widehat B P_{S'},\qquad \widehat B=S\widehat T S^*,
> $$
> where $S'$ is the next physical inclusion.
>
> **Proof.** Use the exact sandwich of §6 step 2 and $S'=SI$. All prior projections remain in the old rows. The new projection in this formula is the full lifted range projection.
>
> **⟨2⟩2.** Start the comparison on the original ring with $e^{-(h/m)D_m}$. At a step cube the comparison matrix and sandwich it by
> $$
>           E+E^\perp P_{S'} E^\perp.
> $$
> This gives the required low block and a positive high block with norm at most $e^{-(3\tau)\Lambda}$.
>
> **Proof.** The sandwich is block diagonal, contractive and identity on $E$. Positivity and the high bound follow by induction, including on the first heat.
>
> **⟨2⟩QED.** The norm error at the next step is at most
> $3 e^{O(n^{2-P})}$ times the old error plus $O(n^{-P})$.
>
> **Proof.** By S4, replacing $P_{S'}$ by the new sandwich operator costs at most $3n^{-P}$ per occurrence by its three changed blocks. Use (S12) and telescope the three old row factors, whose norms are at most $e^{O(n^{2-P})}$ by step 1 and (S12). The comparison factors are contractions. With (S4) at level zero and $3^b\le n$, the total is $O(n^{2-P})$.

**⟨1⟩3.** Equation (S14) holds. Under (H) all $L_j$ used in (S10) are bounded uniformly.

**Proof.** Use (S8)–(S11), the at most $3q_j$ old types and $d_{W_j}\le d_{V_j}$. For four equal columns of type $x$, A52 §1 and A60 §1 give
$$
       \operatorname{Tr}_{\mathbf d}R_x^4
              =\mathcal D \operatorname{Tr}_{1} T_{x,x,x,x}^2 .
$$
The fourth power is insensitive to the sign of a Hermitian spatial column. The scalar in §6 exactly supplies the physical normalization. The old row on this four-copy list has the bound in step 1 at $p=2$. Its heat aspect $2t_j/(4x)$ lies between $h/(6q_0)$ and $h/(2q_0)$. Apply (H) and PR10. The proof of step 1 did not use any bound on $L_j$.

**⟨1⟩4.** Under (H), $\log d_{V_j}\le C\sqrt n\log n$ uniformly.

**Proof.** Use the first option of the minimum in (S14) up to the first $q_j\ge\sqrt n/\log n$. This gives $O(q_j\log^2 n)$ by (S4) and the dimension in §3. From that level onward sum the other option. Its terms are $O(\sqrt{q_j}\log n+\log n+n/q_j)$ by §4 step 7 and step 3. Both geometric sums and the logarithmic remainder fit the claimed bound. The same choice of side projection works for all lists, independent of which minimum bounds its actual rank.

**⟨1⟩5.** Let $C_\beta=B^{\beta/\tau}$ or $S e^{-\beta D'}S^*$. Without (H),
$$
 \operatorname{Tr} C_\beta\le e^{O(n^{3-P})}Z_m(\beta),\qquad
 \|(C_\beta-e^{-\beta D_m})E\|=O(n^{3-P})
                                                                    \tag{S16}
$$
for the stated $\beta\ge\tau$.

> **⟨2⟩1.** The trace upper bounds hold.
>
> **Proof.** Apply step 1 at $p=\beta/\tau\le Cn$. For the canonical operator use min–max on the compression $D'$, extending the original list of levels beyond its rank.
>
> **⟨2⟩2.** For $1\le v\le2$ and $0\le X,Y\le2$, $\|X^v-Y^v\|\le16\|X-Y\|$.
>
> **Proof.** At the endpoints telescope. For $r=v-1\in(0,1)$ integrate $\lambda^{r-1}X^2/(X+\lambda)$ from zero to infinity and divide by $\int_0^\infty\lambda^{r-1}/(1+\lambda)\,d\lambda$ to get $X^v$ by scalar substitution. For $\lambda\le1$ write $X^2/(X+\lambda)=X-\lambda+\lambda^2/(X+\lambda)$ and use the resolvent identity. For $\lambda\ge1$ subtract the two products directly. The respective differences are bounded by $2\|X-Y\|$ and $8\|X-Y\|/\lambda$, both at most $16\|X-Y\|/(1+\lambda)$.
>
> **⟨2⟩QED.** The norm assertions follow.
>
> **Proof.** Split $\beta/\tau$ into at most $Cn$ summands in $[1,2]$. Apply ⟨2⟩2 and step 2, telescoping against its block diagonal comparison. The unaltered factors together cost at most $e^{O(n^{3-P})}$. For the canonical operator use the heat assertion of (S6).

**⟨1⟩QED.** Under (H) one has (S15).

**Proof.** Write $F=e^{-\beta D_m}$. On an eigenvector $\xi$ in $E$ of eigenvalue $\lambda$ for $F$, spectral calculus gives
$\|(\sqrt{C_\beta}-\sqrt\lambda)\xi\|^2\le\|(C_\beta-\lambda)\xi\|$
by the scalar squared-root inequality and Cauchy–Schwarz. Thus
$$
 \operatorname{Tr}(\sqrt{C_\beta}\sqrt F)\ge
 Z_m(\beta)-\left[O(n^{(3-P)/2})+e^{-\beta\Lambda/2}\right]Z_m(\beta/2).
$$
All discarded diagonal terms in the pairing are nonnegative. Now use (S16) to expand the squared Hilbert–Schmidt difference of the roots. Under (H) both trace factors are bounded. Apply $\|X^2-Y^2\|_1\le(\|X\|_2+\|Y\|_2)\|X-Y\|_2$ and $m$ comparable to $n$. This proves (S15). Without (H) the two trace factors remain in this argument and can be large. There is no assertion of trace control at fractional powers below one of a long final row.


## 8. The open spatial comparison and physical products

**Inputs.** Use S2 with (H), $m$ comparable to $n$ and $\beta$ in a fixed compact subinterval of $(0,\infty)$. For the spatial assertion take a level-$j$ word of at least two columns with total width $m/2$ and $\beta=p t_j/m$ for an integer $p\ge1$. Thus the doubled width is an allowed even size with a tiling by the half and its reverse. The even column widths require $m$ divisible by four for this half comparison. A four-column final tiling on such an $m=n$ can be chosen in two mirrored halves by the width intervals in §2. Use the actual turned product $Y_j$ on $p$ time slots multiplied by $e^{\beta m e_m/2}$. Lift it by the product of the time inclusions down to the original $p3^j$ slots in $V_0$. Write $\widetilde Y_j$ for this extension by zero and $\widetilde Y_0$ for the original spatial product over the same width, with the same scalar.

**Output S8.**
$$
             \|\widetilde Y_j-\widetilde Y_0\|_{2,\mathbf d}=o(1).
                                                                    \tag{S17}
$$
This compares spatial operators on the original histories of §3, including their exterior rank losses. In physical time one has (S15) with any fixed ordered list of norm-one insertions between positive spacings $\beta_i\ge\tau$ individually in a compact positive interval. Real times for the row logarithm converge on fixed energy bands. The canonical Hamiltonian also compares marked real-time products on the much larger band in (S6), with the output condition below. Every sequence of original rings has a joint physical heat extraction and, for $q_j/m\to0$, exactly the same represented local actions on the reduced spaces in those charts. These claims concern the original adjoint pairs with physical outputs.

**⟨1⟩1.** At one step in (S17), let $r$ be the number of immediately preceding time slots around this period, so $r\ge3$. Expand the squared weighted norm of the difference of the two consecutive half products, both on these $r$ old slots. Each of the four pairings turns into $\mathcal D$ times a physical unit trace of a product of $r$ factors, each of the form
$$
                 X_i=S\,\widehat T_i\, P_i S^* .
$$
Here $S$ denotes the preceding physical inclusion on the doubled width, $\widehat T_i$ one preceding row with a subset of its history interfaces modified as in (S12), and $P_i$ identity or a product of the new physical range projections on a subset of the old blocks.

**Proof.** The adjoint reverses the half's order of column types. The old children of a new type are the palindrome $y,z,y$ with the corresponding real inclusions. Thus in either mixed pairing the old doubled list is the same. The two exterior time isometries on a new half lift compose to the corresponding range projections, including at a seam next to an old half. At a join of two new columns they give the same projection once. By (S11) all of these are separate old-slot projections. On the other axis the new physical projections occur at the time joins between triples and only on the part using the new tiling. They are the $P_i$ above, independent of any choice on the opposite half. The old list has at least twelve columns. Use A52 §1, A60 §1 and the normalization of $Y_j$. Lifting by $S$ does not change the trace or the order of factors. No projection slides through an intervening physical row in this calculation.

**⟨1⟩2.** All four resulting unit traces equal
$\operatorname{Tr}_1 e^{-\beta D_m}+O(n^{4-P})$
uniformly in $r$.

> **⟨2⟩1.** Write $u=t_{\rm old}/m=\beta/r$. For every factor,
> $$
> \|X_i-(E e^{-uD_m}E\oplus H_i)\|\le C n^{2-P},\qquad
> H_i=E^\perp X_i E^\perp,\quad
> \|H_i\|\le e^{-u\Lambda}+C n^{2-P}.
> $$
>
> **Proof.** Use step 2 of §7 for the preceding $B$, and (S12) for the subset modification. The projection $SP_iS^*$ contains the full doubled new physical range for this list. Thus its error from identity on $E$ is at most $n^{-P}$ by S4. Its two off-diagonal blocks are bounded by the same number. Multiply the estimates and keep the actual complementary block.
>
> **⟨2⟩2.** For $r\ge4$, both the old and comparison factors have Schatten $r/2$ norms at most $e^{C n^{2-P}}(1+2Z_m(\beta/2))^{2/r}$ up to a change in $C$. For $r=3$ both have bounded Schatten two norms.
>
> **Proof.** For $r\ge4$ use §7 step 1 and (S12) since $r/2\ge2$. For the comparison use the two separate blocks and the same bound on the compressed high block. For $r=3$ we instead use Schatten **two** on the two unchanged factors of every telescoping term. In that case the same calculation with $2u=2\beta/3$ gives a bounded Schatten two norm. To control the high product for $r=3$ use two such norms and one operator norm.
>
> **⟨2⟩3.** Replacing all factors by the comparisons costs $O(n^{3-P})$ in trace norm.
>
> **Proof.** For $r\ge4$ use exponent $r-1$ on the $r-1$ unchanged factors, bounded by the $r/2$ norm. For $r=3$ use exponent two as above. Their total cost is bounded by (H) and $r\le Cn$. Use operator norm for the one changed factor. Sum by Hölder.
>
> **⟨2⟩QED.** The complementary product is negligible.
>
> **Proof.** For $r\ge4$ use exponent $r$ on each $H_i$ and $\|H_i\|_r\le\|H_i\|^{1/2}\|H_i\|_{r/2}^{1/2}$. For $r=3$ use the last sentence of ⟨2⟩2. In either case $u\Lambda=t_{\rm old}w/8\ge h w/8$, so the operator bound in ⟨2⟩1 is $O(n^{2-P})$ and its required power is at least one. On $E$ the product is the exact heat. Its missing tail has trace at most $e^{-\beta\Lambda/2}Z_m(\beta/2)$. Combine with ⟨2⟩3.

**⟨1⟩3.** The spatial assertion and the positive-time product assertion hold.

**Proof.** The common traces of step 2 cancel in the squared difference. Each one-step norm is $O(n^{(4-P)/2})$. Lower slot inclusions are isometries for the weighted norms on each puncture, so the $O(\log n)$ differences telescope to (S17). For the physical product lift each mark individually as $S^*M_i S$ in its retained coordinates. When expanding, adjacent embeddings give precisely the zero-extended heat factors with the original $M_i$ between them. Use (S15) in a telescoping trace norm estimate. The other factors have bounded operator norms. This includes rectangular contractions represented on the common direct sum. It says nothing about adjacent unsmoothed marks whose intermediate output may escape.

**⟨1⟩4.** For any fixed band $D_m\le K'$ the lifted logarithmic real times of the row and the canonical real times agree with the original on the full output, uniformly on bounded real-time intervals.

**Proof.** The canonical estimate is (S6). For the row let $L$ be the inclusion of that band, $A=e^{-\tau D_m}$ there, and $\sigma=e^{-\tau K'}$. The common upper bound on $\tau$ gives a uniform lower bound on $\sigma>0$. By (S3), $\|B L-L A\|\le C n^{2-P}$. On $P'=1_{[\sigma/2,\infty)}(B)$ put $X=P'L$. On its complement integrate the derivative of $e^{vB}(1-P')L e^{-vA}$ over $v\ge0$. This gives $\|(1-P')L\|\le2C n^{2-P}/\sigma$. On $P'$ insert the residual between $(B|_{P'}+s)^{-1}$ and $(A+s)^{-1}$ and integrate over $s\ge0$. The scalar logarithm formula gives
$\|(\log B|_{P'})X-X\log A\|\le 2C n^{2-P}/\sigma$.
Divide by $\tau\ge h/n$ and apply the unitary intertwining integral. Use zero extension on any kernel and the complement estimate just obtained. No logarithm on the kernel is needed.

**⟨1⟩5.** Suppose a fixed list of bounded original marks and their adjoints, interspersed with bounded real times, acts on inputs in $D_m\le K'$. For canonical time it suffices that every exact right-hand partial product have norm tail $o(1)$ above $\Lambda$, uniformly on this input band. For row-log time it suffices that the tails vanish in the iterated limit at **fixed** increasing energy cutoffs.

**Proof.** Telescope from the right, using original partial products as inputs. On a replacement of time use (S6) or step 4, with contractivity on the tail. For the lifted compression of $M$ use
$$
 \|(P_S M P_S-M)\xi\|
   \le \|M\|\|(1-P_S)\xi\|+\|(1-P_S)M\xi\|.
$$
Test the two adjacent original partial products with (S3). Include the empty partial product at an exposed end. The comparisons are on the full output. Repeat with adjoints when required. For canonical time the first tail test holds for bounded word contractions on $O(\log n)$ original cells at arbitrary locations. Indeed the commutator series with $H_m$ gives $\|e^{sH_m} M e^{-sH_m}\|\le(1-6Js)^{-\ell-3}$ for $\ell$ such cells and $6Js<1$. Before commutator number $a$ there are at most $3(\ell+a+2)$ intersecting terms, each commutator costing at most $2J$, and division by the total factorial gives the binomial series. Real times commute with this conjugation. Insert it between the band projections for the entire partial product. The resulting bound is $\exp(O(\log n)-s(\Lambda-K')/m)$, smaller than every inverse polynomial. This high cutoff by itself gives no tightness at fixed energy.

**⟨1⟩6.** Under (H) every sequence has a subsequence of joint placements with trace-norm heat convergence at all positive times, in which the lifted reduced descriptions have the same physical time.

**Proof.** Order energy eigenvectors in each puncture, place them in fixed orthogonal copies of $\ell^2$, and extract coordinatewise convergence of energies allowing $+\infty$ for absent levels. For any fixed $s>0$ the decreasing heat entries at time $s/2$ are bounded by $C_s/i$ at index $i$ by (H), so their squares have a common summable majorant. This gives trace convergence for every $s$ on the same extraction. The heat at any such time has the same support, containing a unit zero. The same proof applies with the fixed regular-height multiplicities of [L3 §2](../../tube-paths.md). Use (S15) at any one fixed time above all row widths. On the heat support the corresponding real times agree by step 4 and density of the finite-energy vectors, as in [A15 §1 step 4](../../annulus-overlap.md). For row heats at smaller times one still has operator norm convergence by continuous functional calculus. Trace control below the width uses an earlier level. With (G), S1 applied to the original extraction makes the unit support infinite-dimensional.

**⟨1⟩7.** If $q_j/m\to0$, the represented local actions, the included word actions and their ordered products agree on this extraction. This also holds on any supplied extraction with operator norm heat convergence at a common positive aspect.

> **⟨2⟩1.** The lifted range projections converge to identity strongly on physical inputs.
>
> **Proof.** On the image of the limiting original heat use norm convergence and $\|(1-P_S)e^{-sD_m}\|\le n^{-P}+e^{-s\Lambda}$. Use density and uniform boundedness.
>
> **⟨2⟩2.** Fine-to-reduced compression and reduced-to-fine local lifting have a vanishing collar.
>
> **Proof.** On the covering interval of blocks use the product $v$ of its inclusions. Compress by $v^*(\cdot)v$. For a reduced word $B_0$ use the local lift $v B_0 v^*$ with identity off the interval. This is a possibly nonunital star homomorphism there and intertwines the reduced action on the entire retained space. On regular heights use $1_a\otimes v$ for each incoming simple $a$ by L3 §2. Padding at the left resolves the old incoming height on the intervening path. The endpoint matrices still fix the two endpoints. These constructions agree on words. The recuts use A1. The collars are $O((q_j+1)/m)$ by the width bound and restoration of the original cell origin.
>
> **⟨2⟩QED.** The two conversions preserve the represented local actions.
>
> **Proof.** Suppose a uniformly bounded family and its adjoints converge on physical inputs in the whole output with physical limits. On a fine family, projections on input and limit output in ⟨2⟩1 give the same limit for the compression. On a reduced family, the local lift agrees on the range projection and the remaining input tends to zero by ⟨2⟩1. Use ⟨2⟩2 on inner arcs and allow a slightly larger inner arc, then generate the interval algebras. Replace factors successively from the right on the resulting physical outputs to obtain the ordered products, including bounded real times. The argument applies to the inclusion at the same time.

**⟨1⟩QED.** All assertions of S8 hold.

**Proof.** Steps 1–3 give the spatial and positive-time comparisons. Steps 4–7 give the physical assertions. Together with §§3–7 they prove S2. A subsequential placement sorted by energy does not select a canonical field or a full-sequence comparison. The adjoint and output-energy requirements of [A23 §2](../../joint-heat.md) still matter.


## 9. A finite time side cannot be a faithful infrared fixed point in this chart

This section uses **reviewed inputs only**. A related state obstruction with weaker hypotheses and one point of contact is proposed in [physical.md §§1–3](physical.md). The argument below concerns a whole physical heat operator across a bipartition. It does not import the proposed state obstruction.

**Inputs.** Let the original sequence pass [PR1 §§1–2](../principle.md) for a nontrivial unitary fusion category. No reflection condition is needed here. Work on the unit puncture. Split the ring into two physical words $X_n,Y_n$ converging to complementary arcs of strictly positive lengths, in a recut at their common boundary. Use the orthogonal decomposition
$$
 K_{1,n}=\bigoplus_a H_{a,n}\otimes G_{\bar a,n},\quad
 H_{a,n}=\operatorname{Hom}(a,X_n),\quad G_{\bar a,n}=\operatorname{Hom}(\bar a,Y_n)
                                                                    \tag{S18}
$$
with normalized simple cups and isometric multiplicity bases, as in [PR51 §1 step 1](../charged-order.md). Embed it into $(\bigoplus H_{a,n})\otimes(\bigoplus G_{\bar a,n})$. An operator's Schmidt rank means its rank as a tensor of the two Hilbert–Schmidt operator spaces after extension by zero in this embedding. For $b>0$ put
$$
       F_n=\frac{e^{-bD_{1,n}}}{\sqrt{\operatorname{Tr}e^{-2bD_{1,n}}}} .
$$

**Output S9.** For every fixed $r$,
$$
  \sup_{\|M\|_2\le1,\ {\rm Schmidt\ rank}(M)\le r}
                 |\operatorname{Tr}(M^*F_n)|\ \longrightarrow\ 0 .
                                                                    \tag{S19}
$$
This rules out a fixed finite categorical dimension on each of the two time sides for any bounded stack of rows whose **actual lifted** network separates there. It allows arbitrary physical boundary dimensions and arbitrary tensors inside either part. The statement even excludes a fixed strictly positive normalized overlap. For growing rank the proof supplies no rate.

**⟨1⟩1.** On a PR1 extraction, the represented unit algebra $M$ of the limiting first interval has no nonzero minimal projection.

> **⟨2⟩1.** If $e\in M$ were a nonzero minimal projection and $\rho$ a normal unital charge endomorphism localized strictly inside the first interval, there would be a nonzero $T\in M$ with $T x=\rho(x)T$ for $x\in M$.
>
> **Proof.** By [PR8 D1](../inclusion.md) the algebra is a factor. The join of all unitary conjugates of $e$ is a nonzero central projection and hence one. Thus every nonzero projection $p$ has $p M e\ne0$. Taking the polar decomposition of a nonzero element gives an isometry from $e$ to a subprojection of $p$ by minimality. Take a maximal orthogonal family of range projections of such partial isometries $v_i$ with $v_i^* v_i=e$. The sum of the ranges is one by the same reasoning. These are countably many on the separable physical space. Since $\rho$ is faithful here by PR8 D1, take $w$ with $w^*w=e$, $ww^*\le\rho(e)$. The strong sum
> $$
>                 T=\sum_i \rho(v_i) w v_i^*
> $$
> has $T^*T=1$ by orthogonality of both families. It intertwines the matrix units $v_i v_j^*$ by direct multiplication. Every finite corner of $M$ by these ranges is spanned by the matrix units since $eMe=\mathbb C e$. The corners increase to the whole algebra in the strong sense, and normality gives the equation on all $M$.
>
> **⟨2⟩QED.** Such an intertwiner is impossible for a nonunit simple charge.
>
> **Proof.** Choose the removed line point outside the closed interval. Nontriviality gives a nonunit simple of the centre by its global dimension $\mathcal D^2$. Apply PR8 D2 step 1 and QED to its localization in a strictly smaller subinterval. By locality $T$ intertwines on the two exterior intervals too. Strong additivity at the endpoints and normality extend these identities to the line. PR8 D2 step 1 excludes any nonzero bounded intertwiner from the identity. This proves step 1.

**⟨1⟩2.** On every fixed bounded-energy unit band, the largest squared Schmidt coefficient in (S18) tends uniformly to zero.

> **⟨2⟩1.** Otherwise there are minimal projections $p_n$ in the first finite word algebra whose weak physical compressions converge to $0\ne P\in M$ with $0\le P\le1$.
>
> **Proof.** The top squared coefficient is the maximum expectation of such a projection, by singular value decomposition in the multiplicity blocks. Choose a violating sequence of unit vectors on the band and projections, then take the common PR1 extraction. In the ordered comparison the vectors have a norm convergent subsequence with physical limit, since their indices are bounded by the fixed-temperature heat bound and only finite levels occur there. Pass to a weak limit of the projected operators on the separable physical space, keeping the positive expectation. This limit commutes with the inner complementary algebra, by finite disjointness and full-output implementation of its elements and adjoints from [PR2 V4 step 2](../vacuum.md). The complementary interval is generated by its inner algebras. Thus $P\in M$ by PR8 D1 duality.
>
> **⟨2⟩2.** Let $f_1,\dots,f_l$ be any orthogonal projections in $M$. There exist representatives $Y_{i,n}$ in the finite first word algebra implementing $f_i$ with adjoints, and satisfying $\sum_i Y_{i,n}^*Y_{i,n}\le1$.
>
> **Proof.** For this sequence of finite interval algebras the implementable algebra is weakly closed by [L78 §§1,3–4](../../local-reconstruction.md). It contains every fixed inner interval algebra by PR2 V4 step 2 and hence $M$. Use unitary representatives of $2f_i-1$ and average with identity to get contractions $C_{i,n}$ implementing $f_i$. Put $B_{i,n}=(1-C_{i,n}^*C_{i,n})^{1/2}$ and $Y_{i,n}=C_{i,n} B_{i-1,n}\cdots B_{1,n}$. Products and continuous functional calculus on these contractions implement the corresponding products and functions by uniform polynomial approximation. Orthogonality gives $f_i$ as desired. Telescope the squared products to get the upper bound.
>
> **⟨2⟩3.** For some $\lambda_i\ge0$, $\sum_i\lambda_i\le1$,
> $$
>                         P f_i P\le\lambda_i P .
> $$
>
> **Proof.** By finite minimality, $p_nY_{i,n}^*Y_{i,n}p_n=\lambda_{i,n}p_n$ with nonnegative coefficients summing to at most one. Extract their limits. On a physical vector $\xi$ the outputs of $Y_{i,n} p_n$ on its placed inputs converge weakly against every physical test vector to $f_i P\xi$, by adjoint implementation. Thus the squared norm of $f_i P\xi$ is at most the lower limit of the full squared norms, equal to $\lambda_i\langle\xi,P\xi\rangle$ by the scalar formula. No product of two merely weak limits was taken.
>
> **⟨2⟩QED.** The assumed nonvanishing coefficient is impossible.
>
> **Proof.** Take a nonzero spectral projection $Q=1_{[\delta,1]}(P)$ with $\delta>0$. By step 1 it contains $l$ nonzero mutually orthogonal projections $f_i$ for arbitrarily large finite $l$, by successively splitting projections. Sandwich the inequality of ⟨2⟩3 by the inverse of $P$ on $Q$. It gives $f_i\le\lambda_i P^{-1}|_Q$, so $\lambda_i\ge\delta$. This contradicts the bound on their sum.

**⟨1⟩3.** The largest Hilbert–Schmidt Schmidt coefficient of $F_n$ tends to zero.

**Proof.** For any unit vector $\xi$ the coefficients of $|\xi\rangle\langle\xi|$ as a Hilbert–Schmidt tensor are the pairwise products of its vector Schmidt coefficients, by expanding in the corresponding matrix units. Thus its largest coefficient is the top squared vector coefficient. In the sum defining $F_n$ keep levels through a fixed $K$. Their absolute coefficients sum to at most $\operatorname{Tr}e^{-b D_{1,n}}$, uniformly bounded. Apply step 2 and the matrix operator norm triangle inequality for the reshaped coefficients. The remaining Hilbert–Schmidt norm is at most $e^{-bK/2}\sqrt{\operatorname{Tr}e^{-bD_{1,n}}}$, since the denominator is at least one. Send $K$ to infinity after taking the size limit.

**⟨1⟩4.** A lifted disk network separating at the two cuts with time-side objects $W,W'$ has operator Schmidt rank at most $C d_W d_{W'}$ in (S18).

**Proof.** Fix the two ordinary simple labels of the input and output decompositions in (S18). Contract all of the first interval with its input and output multiplicity positions fixed. The resulting data lie in a space of the form $\operatorname{Hom}(a W,W'a')$, up to bends, of dimension at most $d_a d_{a'}d_W d_{W'}$. The other interval pairs bilinearly with these data by the normalized simple cups and the side closure. No multiplicity indices remain at the two simple endpoints. Sum over finitely many label pairs. The argument allows arbitrary input and output isometries confined to their respective intervals. For a stack use the tensor products of all side objects at each cut.

**⟨1⟩QED.** The normalized overlap vanishes.

**Proof.** On rank at most $r$ and Hilbert–Schmidt norm at most one, the sum of the matrix Schmidt coefficients is at most $\sqrt r$ by Cauchy–Schwarz. Multiply by step 3's largest coefficient to obtain (S19). Use step 4 for the boundary statement.

**Consequence.** A bounded stack at fixed physical aspect with a faithful heat limit in these physical cuts must increase its time-side ranks. This is separate from the need to increase a physical block rank. It applies even to exact resummations of returns if the lifted answer has this bounded separated representation. A map with additional tensors crossing the cuts must count their actual side dimensions too. No exclusion of general circuits, memory with growing rank or ordinary fixed points of an unmarked tensor equation follows.


## 10. Adversarial check of the binary proposal

**Verdict, same model only.** I checked [wilson-check.md](wilson-check.md), SHA-256 ec298ec830b21cf5a52f4f64a230bbe0e1461b4a5e46b633d22157764f0e807c, with [wilson.md](wilson.md) SHA-256 a4d4798a966c2622b82e05d2145eb3d84e439460cbb24e707767b52ca687315e and [physical.md](physical.md) SHA-256 692fde0699c8fb37edc5e4f5bca4024988d8340a73ed9e8ac384bddf78adc2c4 as context. I found one incorrect geometric sentence in C5 step 3. Its conclusion survives the repair below. I found no further contradiction in C2–C7c with the scopes below. This is a proposed check by GPT-6.3 Astra on 22 December 2026. It is not independent acceptance.

### The geometric repair

**Inputs.** Use C5 with pairs, the single-half physical isometry denoted by $w$ in (C10), identity when $j=1$, and the single-half time isometry denoted by $k$. Keep both side cuts specified there.

**Output.** Replace “at every old spatial interface” in C5 step 3 by “at each old spatial interface between distinct new columns, with identity inside each new column.” Make the corresponding replacement at the old temporal interfaces in the spatial proof.

**⟨1⟩1.** The new row is $I^* A^2 I$ where $I$ is the product of $w\otimes w$ and $A$ is the old row with $kk^*$ on the alternating interfaces between consecutive pairs.

**Proof.** The exterior isometries of a new column at a joined side multiply to $(kk^*)\otimes(kk^*)$. The two constituent old columns were joined before that inclusion was applied. Their mutual interface still carries the old identity. Thus the same alternating modification occurs on both time slices. Each modified row is Hermitian by the time reversal of C5 step 2. In particular for the polynomial slots one must use the cup incorporating their real orthogonal reversal involution. Concretely, on the count-$l$ multiplicity space twist one leg of its ordinary cup by the involution of the reversed simplex, tensor with the nested cup of $X^l$, and sum over counts. The involution is real symmetric orthogonal, giving the same zigzags and normalization. All the indicated count restrictions are invariant in this convention.

**⟨1⟩2.** The new spatial column is $K^* B^2 K$ with $K$ the product of $k\otimes k$ and $B$ the old column around twice as many slots with $ww^*$ at the interfaces separating old time pairs.

**Proof.** The collapsed horizontal inclusions multiply to $(ww^*)\otimes(ww^*)$ only between time pairs. The identical even pattern in the two spatial columns gives the displayed square. C1 supplies the unprojected Hermitian column and the open reflected half-coupon identity. The physical projections are bar-real by C3 step 1. Their adjoints and recuts are those of A52 §1 step 1, just as in §§3,6 above. This applies also at a closure with only one new time slot, since the two old slots have exactly one external and one internal join. It does not require the two sides of the rectangle to be the same object.

**⟨1⟩QED.** The repaired square argument applies in both directions.

**Proof.** The corrected factorizations imply positivity at both new cuts. At level zero use C1 and W3–W4, with a square in space unless W1 (2) holds. The analyticity argument in C5 step 4 establishes generic invertibility for the physical row only. It establishes no stability of its logarithm at small eigenvalues.

### Checks of hypotheses, estimates and scope

* **C2 steps 1–2.** The selector at a retained polynomial acts identically also under adjunction by contraction. Its physical reflection is simultaneous reversal with complex conjugation on the two time coordinates, without a swap of the spatial neighbours. Thus a real selector satisfying the stated reversal requirement can be nonselfadjoint. The coefficient Hilbert norm in W2 step 1 / ⟨2⟩2 absorbs this operator on one side at a time. At $k=0$ the selector is identity. Removing an $A$ severs the occupied run, and removing a $B$ separates the two incident maps because they act on distinct strands. W2 step 3 uses total order less than $n$ precisely to find an empty edge. A fully occupied cycle retains the closing cost. Full-row positivity comes from W3's relative inverse and homotopy, not from pointwise positivity of the kernels. The paired exterior selectors multiply at coincident cuts, in their actual order. Their product still obeys the required conditions. Repeating the pattern in each temporal bin is the reason the mixed trace is a real trace of a power. Different bin patterns require C2 step 4.
* **C2 steps 3–QED.** At signed detail choices the Schatten product bound applies on each separate puncture using even $n$. On each side of the pairing the word is multilinear in the slots. Independent signs per detail and position give different characters for every different history, including a different choice at the same position. Their mean squares therefore add without a depth factor. The lower bound is needed only for the all-kept word. No positivity of a particular signed detail slab is needed. The marked extension uses the physical trace estimate before turning the whole mark. It gives no uniform norm for arbitrary separately turned local insertions.
* **C3 steps 1–4.** Restriction to a bar-invariant subobject uses the restricted common cup and the same simple dualities, without a real basis for every simple multiplicity. The allowance for the low copy of each parent label grows by at most $2J$ at a binary step because only one child need pay that allowance. The imaginary conjugation costs at most $e^{4s h_j}$ for two internal edges. The choice $s=c_0/(1+\log_2 n)$ covers all levels. In the deleted-edge estimate a fixed evolved deleted edge is held constant while integrating the nested commutator equation. Before commutator $a$ at most $a+2$ edges intersect the support. These are the same estimates as §4 here, with binary children. The scale $4\Lambda$ is $nw/2$, so the deleted-site gap indeed leaves an unscaled margin $w/2-C(j+2)-2J$. The proof uses the PR10 joint minimum. There is no assumption of heat growth.
* **C3 step 5 and C4.** The compression residual has its first projection on the low side. In $T^*T BY-Y X^*(AX-XB)Y$ the nonsymmetric terms cancel to give the positive $T^*AT$. Taking norms before absorbing $2\Lambda$ works. The chosen heat time inverts on the smaller band at a polynomial cost once, avoiding a product of $O(n^2)$ norms over levels. C4 (C8) removes an exponential fraction only above the specified scale and for the nonexceptional open sums. It still permits exponential rank. The Jensen step for (C9) needs bounded unit heat at one aspect on the **enlarged** even rings. The strictly stronger rank conclusion is conditional. The original ground comparison is made on the full joint list, since the product of open minima need not fit the unit puncture.
* **C5 step 1, C6 steps 1–3.** A horizontal section becomes the projection of one aligned level only because the time grids match in every column. On one original vertical interface the count intervals are nested or disjoint. Since all use the same threshold $R$, a larger interval implies the smaller constraints at that interface. After removing redundant tests, the selected interval variables cannot overlap on one edge and one fine time. With $|z|\le2$ the connected estimate uses $64C_0 h$, the Hermitian-part bound is $3Jd_0$ and each selected interval contributes at most $\delta_*$. Summing Cauchy tails and using inclusion and exclusion costs at most (C13) since there are at most $n2^j$ such intervals. All physical range projections remain inside that product. This proof would fail if fresh global time polynomials coupled the two sides of an internal physical projection. It also does not justify simply replacing $\delta_*$ by a multiple of $n$.
* **C6 step 4–QED and C7 steps 1–3.** The comparison is to a positive palindrome, with every $E^\perp$ heat step charged. Its norm estimate by itself need not exclude spurious thermal weight. C7's use of $N^{2/P}$ is valid specifically because $P=\beta/\tau\ge\beta n/\delta_*$, whereas $N$ grows at most exponentially in $n$. Splitting into summands in $[1,2]$ requires every spacing to be fixed positive as stated. The high tail $N e^{-\beta\Lambda}$ absorbs the full rank. The relative bound on the joint and unit lists uses a zero of the original energy and does not give a relative bound on a disappearing sector. For growing microscopic time we replaced this argument by the independent Schatten estimates (S3),(S16).
* **C7 step 4, C7a.** In the Sylvester estimate the separated spectral sets are the lower part of $T$ below $\sigma/2$ and the original band where $e^{-\tau D}\ge\sigma$. Only on the other part of $T$ does the logarithm have a controlled divided difference. The polynomial cost $1/\sigma$ is harmless for short words because the conjugation tail is estimated on $L=l n\log n$ and the final bin is bounded in microscopic units. At macroscopic bin width the row log need not give this comparison. The canonical generator (S6) remains available. On both constructions a growing cutoff cannot certify physical outputs of an unsmoothed operator.
* **C7b.** The common sign and subtraction on all punctures and the original $E_{m,n}$ matter. At the unit gap the inverse on the excited space is uniformly bounded, and adding the ground projection before inversion is legitimate on the indicated spectral domains. The coarse mark's two adjacent range projections cancel next to the retained reduced inverse, which is zero off its support. High-frequency tails cost the original $O(n^2)$ per source, hence the $O(n^4)$ factor in step 4. The comparison of order entropy requires the dimension-independent continuity estimate of W7b step 4 and [PR51 §1](../charged-order.md) on the original fixed windows and gaps. These are tests of the original Hamiltonian via transferred measurements, not PR68 applied to a log with no known local density.
* **C7c.** At a fixed support the reverse lift is a possibly nonunital homomorphism, and the forward compression has the usual Schwarz defect. In the stated extraction, full-output convergence and the strong convergence of the lifted range projections on the physical support remove that defect for the stated representatives. Shrinking block angle is essential for the local algebra conclusion. No isometries between different circumferences, no automatic physical outputs for all local contractions and no trace convergence from just the supplied operator-norm placement are implicit. Under a one-temperature bound there is the separate subsequence construction of §8 step 6 here.

### Multiplication and the fixed-point question

The energy and heat comparisons in §§4–8 use the same microscopic sum at the original size. The compressed generator is actually local, whereas the power comparisons concern the actual tensor with its old internal projections. These two prescriptions can be compared on the stated physical data. A replacement of a temporal power by a compressed logarithm at every step is unnecessary.

For a fixed operator $X$ and a chain of inclusions $V_i$ as in [L88 §1](../../filter-defect.md), the diagonal multiplicative defect in a terminal vector is exactly the sum of the transported squared exit norms. In contrast, the op-norm error for a changing heat power in (S3) requires the sector and discarded-state estimates. [A15 §2](../../annulus-overlap.md) records the distinct closed weight, and A23 §2 still tests the representatives. The two-copy example of A15 §2 has zero exit defect and loses half the Gibbs weight.

The surviving obstruction S9 applies to the actual answer of any proposed return-kernel resummation in the specified chart. Any scale-independent finite time rank with bounded period count and no extra connections across the physical cuts is impossible for a passing interaction. This does not exclude a transfer family with growing histories, a circuit carrying correlations across every cut or a critical fixed point in different coordinates. The positive iteration here gives neither the one-density comparison across sizes of [PR95 §1](../refinement-energy.md) nor a proof of (H),(G), preparation or the common-speed response for an interaction selected from arbitrary category data. The gap-and-heat consequence S1 forces a genuine tower **if** those margins hold. Proving them, and the remaining tests of [PR68 §§2–4](../neutral-reconstruction.md), remains open.


## 11. Can one test the heat bound inside the iteration?

**Inputs.** Use S2 without (H) or (G). Use the actual finite transfers and the original common subtractions. All finite bases below are in the full even schedule. The symbols $B_0^*,B_1^*$ below denote real bounds, not operators. This is an all-scales test, not a certificate from finitely many levels.

**Output S11a.** For any one fixed starting $h>0$, (H) is equivalent to a uniform bound on the measured $L_j$ of (S10) over all sufficiently large final sizes $n$ and all $j<b(n)$.

**⟨1⟩1.** A bound on the $L_j$ gives a bounded unit heat at one aspect on every sufficiently large multiple of eight.

**Proof.** Fix $j$ and $x\in I_j$. Let the final working size $n$ tend to infinity through even sizes, keeping these two indices fixed. On the ring of length $4x$, $\Lambda$ of (S3) eventually exceeds the entire spectrum. Hence (S3) gives operator norm convergence to the exact heat in this fixed finite dimension and thus convergence of the trace of the square. The equality in §7 step 3 proves a bound independent of the chosen $x$ on $\operatorname{Tr}_1 e^{-[2t_j/(4x)]D_{4x}}$. Increase the aspect to $h/(2q_0)$. The sets $I_j$ cover all sufficiently large even $x$.

**⟨1⟩QED.** The uniform bounds are equivalent.

**Proof.** For (H) on all large even lengths take $b_*=h/(2q_0)$ and $T=b_*m$. Use the largest multiple of eight $l\le m$ in PR10 T-C step 2. At $l$ use $T/l\ge b_*$ and T-A to bound the weighted trace. Then apply the power monotonicity of that step with $m/l$ bounded, and the bulk bound. This proves (H). The converse is §7 step 3. The order of limits in this test could require runs much larger than $4x$.

### A criterion using only final transfers and finite base rings

**Inputs.** For each even $n$ choose one four-block final tiling as in §2. Use its actual normalized transfer $T_n$. Put
$$
 b_*=\frac{h}{2q_0},\qquad \tau_n=\frac{t_{b(n)}}{n},\qquad
 k_n=\left\lfloor\frac{b_*}{\tau_n}\right\rfloor,\qquad
 M_n=\operatorname{Tr}_{\mathbf d} T_n^{k_n}.
$$
Thus $2\le k_n\le6$ and $k_n\tau_n\in[b_*/2,b_*]$. Take $1<B_0^*<B_1^*<\infty$. Choose the even starting size $n_0$ sufficiently large that the operator error of (S3) at the final level is at most $n^{3-P}$ and $[0,\gamma\log n]\subset[0,\Lambda]$ for all $n\ge n_0$, where $\gamma=2(P-5)/b_*$. These thresholds follow independently of (H),(G). Take $n_0$ above twice the minimum schedule size plus four. Require
$$
\begin{split}
 W_l(b_*)&\le B_1^*\qquad(n_0/2-2\le l<n_0,\ l\text{ even}),\\
 M_n&\le B_0^*\qquad(n\ge n_0,\ n\text{ even}),\\
 (1-n_0^{-2})^{-6} B_0^*
       +e^{5 b_* K}n_0^{5-P}(B_1^*)^3&\le B_1^* .
\end{split}                                                       \tag{S20}
$$

**Output S11b.** Condition (S20) implies (H). If $B_1^*<2$ it also gives (G), hence S1. Conversely under (H) there are parameters with (S20). Under (H) and (G) there are parameters with $B_1^*<2$. The dependence on an adjustable $h$ in this last choice calibrates a temperature and leaves the microscopic Hamiltonian unchanged.

**⟨1⟩1.** The part of $W_n(b_*)$ from energies at most $\gamma\log n$ is bounded by $(1-n^{-2})^{-6}M_n$.

**Proof.** In each puncture, consider the descending heat entries $e^{-\tau_n E}$ for those energies. Every entry is at least $n^{5-P}$ since $\tau_n\le b_*/2$. The corresponding ordered eigenvalue of the lifted final row is at least $e^{-\tau_n E}-n^{3-P}$ by min–max applied to the old low subspace and (S3). Thus it is positive and at least $(1-n^{-2})e^{-\tau_n E}$. Raise to $k_n$, use $k_n\tau_n\le b_*$ and $E\ge0$, and sum with the exact positive weights. Zero extension adds no positive powers.

**⟨1⟩2.** The tail of $W_n(b_*)$ above that cutoff is at most
$$
        n^{5-P}\,e^{5 b_* K} W_l(b_*)^3,\qquad
               l=2\lfloor n/4\rfloor .
$$

**Proof.** The tail is at most $n^{-b_*\gamma/2}W_n(b_*/2)$. At $T=b_* n/2$, PR10 T-C step 2 gives $G_1(n,T)\le G_1(l,T)^{n/l}$ by monotonicity of sequence norms of spatial eigenvalues. Substitute $G_1(m,T)=\mathcal D^{-1}e^{T\Lambda_m}W_m(T/m)$. The prefactor is
$$
   \mathcal D^{1-n/l}\exp(T[(n/l)\Lambda_l-\Lambda_n])
                   \le e^{5 b_* K}
$$
since $2\le n/l\le3$ and $|\Lambda_m-mf|\le K/m$. Use $T/l\ge b_*$ and $W_l(b_*)\ge1$. This proves the claimed cost without assuming an upper bound on the heat at colder or hotter scales.

**⟨1⟩3.** For all even $n\ge n_0$ one has $W_n(b_*)\le B_1^*$.

**Proof.** The predecessor $l$ of step 2 is smaller than $n$ and at least $n_0/2-2$. Apply steps 1–2 and (S20) inductively. If $B_1^*<2$, the unit zero contributes one, and each other level contributes at most $B_1^*-1<1$ while its weight is at least one. Thus $g=-b_*^{-1}\log(B_1^*-1)>0$ is a joint gap bound.

**⟨1⟩QED.** The stated converse choices are available.

**Proof.** Under (H), (S15) at the aspects $k_n\tau_n$ gives $M_n=W_n(k_n\tau_n)+o(1)$ by finite bounded sector weights. This is bounded eventually. The base quantities at $b_*$ are bounded too. Take enclosing constants with slack and increase $n_0$ to achieve the last line of (S20). Under (G) as well, choose $h$ large enough first so $\sup_{m\ {\rm large}} W_m(b_*/2)$ is strictly below two, using the gap and a fixed-time bound as in §1 step 4. Leave enough slack for two constants below two, then apply the same argument. Step 3 proves both forward implications.

**What this changes.** Only a bounded number of whole final time periods on a bounded number of spatial sites is tested at each size, including a finite base comparison. Their side spaces can grow. The construction of those tensors still uses the intermediate small cylinders and the unit ground scalars specified in §6. The test does not turn the all-size inequalities into finitely many local inequalities, or derive them from the categorical data alone.
