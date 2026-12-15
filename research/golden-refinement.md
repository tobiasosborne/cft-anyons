# Which larger wavelets can we test on the golden chain?

*15 December 2026. F2. Items 1 to 4 by GPT-6.3 Astra, checked independently by Sol. See the [review](reviews/golden-refinement.md).*

**Question.** Does the filled-detail wavelet already carry the ground state of the antiferromagnetic Fibonacci chain? What is gained by allowing larger wavelets for that Hamiltonian?

**Answer in brief.** The count shift of the half-filled hopping wavelet is wrong even with arbitrarily wide orbital gates. One can match the energy per bond to order $1/b$ using blocks of $b$ cells. To test the state itself, we give a class of gates crossing the boundaries, with exactly the same bond-orbit matrix elements on the periodic path calculation and in total charge one.

## 1. The count obstruction

Use [F1](fibonacci-tree.md), $d=\varphi$, $Y=\tau^2=1\oplus\tau$, and $N$ cells, that is $2N$ strands. Let $H_N=-\sum_{i=1}^{2N}P_i$ on $\operatorname{Hom}(1,Y^N)$, with ground vector $\Omega_N$ and energy $E_N$. Put $\mathcal N_N=\sum_{i=1}^N(1-P_{2i-1})$. The vacancy is exactly the internal cup. Write $m_N=-E_N/(2N)$ and $m=\lim m_N$. Translation invariance gives $\langle\mathcal N_N\rangle/N=1-m_N$. As in [W16′](pair-density.md), $E_N=-2Nm+O(1)$. F1 gives $m>0.722$.

**F2.1.** Suppose a doubling isometry $V_N$ adds exactly $N/2$ occupied slots on every state, with $4\mid N$. This holds for the two-site clusters of [W55](cluster-bank.md) on its sequence $8\mid N$, including the exact block layer on sparse words. Then
$$
\limsup_N|\langle\Omega_{2N},V_N\Omega_N\rangle|^2
\le 1-\big((m-1/2)/2\big)^2<1.
$$
Indeed $0\le \mathcal N_{2N}/(2N)\le1$ has expectation $(1-m_N)/2+1/4$ on the transported vector and $1-m_{2N}$ on the target. Their difference tends to $(m-1/2)/2$. The expectation difference of a positive contraction is at most the trace distance between the two pure states. This argument uses no locality hypothesis. Changing the width of the final number-preserving transform cannot repair it. The estimate concerns this specified count shift, without any conclusion about more general number-changing gates.

## 2. A mesoscopic positive bound

**F2.2.** Choose $1\ll b\ll N$ and divide the coarse cells into $s$ consecutive blocks of widths $b_i\in[b,2b)$, starting at the cut. For each block keep its old cells, then insert $b_i$ new cells in the neutral state $\Omega_{b_i}$. Write $W$ for this isometry. It is implemented by vacancy insertion and one layer of block unitaries, since a unit vector in the neutral block can be rotated to any other by a categorical endomorphism. The Fibonacci braiding gives the accompanying [W18](periodic-bank.md) observable embedding. Each end of a support moves by $O(b/N)$ in angle. Along doublings with $b=\lceil(\log N)^2\rceil$ the collars are summable.

Uniformly on the entire neutral space,
$$
\|(H_{2N}-E_{2N})W-W(H_N-E_N)\|=O(N/b).
$$
Remove the $s$ coarse and $2s$ fine joining bonds. On all retained interiors the Hamiltonians then intertwine exactly. On each new interior the open sum acts on $\Omega_{b_i}$ as $E_{b_i}$ times the vector with a norm error at most one from the absent seam bond. All deleted bonds have norm one. The total operator error before realigning the constants is at most $4s$, and $|E_N+\sum_i E_{b_i}-E_{2N}|=O(s)$ by the ground energy bound. This proves the estimate. The mean occupation of $W\Omega_N$ also differs from the target by $O(1/b)$ as a fraction of sites, by the same additivity and translation invariance.

The energy error **per bond** tends to zero. Resolving conformal energies would instead require control on the $1/N$ energy scale and a dilation of the excitation energies. This estimate gives neither.

## 3. Local gates between blocks

Take $L$ even strands in a doubling to $2L$ strands. Let $J$ keep two consecutive strands, insert a normalised cup, and repeat cyclically. On the fine chain put
$$
A_i=\frac{[P_i,P_{i+1}]}{r\sqrt{1-r^2}},\qquad r=1/d,\qquad
U_i(t)=1+\sin(t)A_i+(1-\cos t)A_i^2 .
$$
**F2.3.** Each $U_i(t)$ is an exact local unitary. A layer applies the same angle at starts in one residue modulo four. With $D$ such layers $G$ and the state map $GJ$, the W18 image of a coarse cell arc is supported inside the hull of its retained cells enlarged by at most $D$ fine cells on each side when the resulting cell arc is proper. A cell is $Y$, two $\tau$ strands. In particular $D=O((\log L)^2)$ would be compatible with summable angular collars.

*Proof.* The adjacent projections $P,Q$ satisfy $PQP=r^2P$ and $QPQ=r^2Q$. Multiplication gives $[P,Q]^3=-r^2(1-r^2)[P,Q]$. The formula is thus $\exp(tA_i)$. Each three-strand gate fits in two adjacent cells. Starts four strands apart have disjoint two-cell hulls, including through the seam because $4\mid2L$. Apply W18 item 7 with width two in each layer. $\square$

## 4. Which Hilbert space is measured?

Use the cyclic height basis of [G5](alternating.md) for $\tau$ with even length. Its two alternating copies of $1,\tau$ give the bipartite graph $A_4$, since $\tau$ fuses $1$ to $\tau$ and $\tau$ to $1,\tau$. The projection onto an adjacent cup uses the vector with entries $\sqrt{d_b/(d\,d_a)}$ for neighbouring $b$ of the common outer height $a$. Thus the [periodic path matrices](../scripts/golden_chain.py) include the seam.

**F2.4.** On the span of disk matchings the closed-path representation agrees unitarily with the neutral one. The identification works simultaneously for the cup insertion $J$ above and the fine circuit $G$, up to the single choice of vacuum phase at each size.

*Proof.* Map each unnormalised neutral matching of [G3](vacuum-circle.md) to the [H16](disk.md) height vector divided by $\sqrt{1+d^2}$. The all-adjacent matching in the path model has squared norm $(1+d^2)d^{L/2}$ by summing each leaf and then the base height. Every matching is a word of the internal reconnection operators on this vector. To evaluate the Gram matrix apply the projections at all the adjacent pairs of the reference matching. On each matching they reconnect to the reference, with a scalar given by the same loop rules in both representations. The projections are self-adjoint and fix the reference. Moving the generating word from one side of an inner product to the other thus proves equality of Gram matrices. This gives a unitary between the two disk spans, intertwining every bond including the seam. The neutral span is the whole neutral space by [T7 item 1](tricritical-input.md) since the full endomorphism algebra acts by the full matrix algebra in the neutral block. Both vacua belong to their disk spans by G3 and G5.

Inserting a cup in a gap with height $a$ increases the degree of the surrounding region by one, and adds a leaf of height $b$. The region weights of H16 therefore acquire precisely the factor $\sqrt{d_b/d_a}$. The normalised insertion divides by $\sqrt d$, and the normalising factor $\sqrt{1+d^2}$ is independent of size. This proves compatibility on each matching. The circuit uses only the bond projections. Thus the vacua and the states selected by spectral projections on Fourier sums of bonds applied to the vacua can be compared using the larger path matrices. This proves no identification of the **entire** closed-path spectrum with the neutral spectrum. $\square$

## 5. A finite transport diagnostic

The [wavelet calculation](../scripts/golden_wavelet.py) uses the index $i$ of the height between edges $i-1$ and $i$ for $P_i$, numbering edges from zero. The first layer starts at heights $0\bmod4$, followed by residues $1,2,3$ and then the same cycle again. Write
$$
Z_L=L^{-1}\sum_{i=0}^{L-1}(-1)^i P_i .
$$
At each size let $\psi_L$ be the normalised projection of $Z_L\Omega_L$ onto the first positive-energy level it resolves. The reference amplitude $a_L=\langle\psi_L,Z_L\Omega_L\rangle$ is positive. For $V=GJ$ compare the signed ratio $\langle V\psi_L,Z_{2L}V\Omega_L\rangle/a_L$ with $a_{2L}/a_L$. This tests the relative phase. The [bond tests](../tests/test_golden_wavelet.py) check the bare insertion at small sizes. In order of residues $0,1,2,3$ they check $J^*P_{4i+s}J$ against $r^2 1,P_{2i+1},r^2 1,1$. The first and third entries use a single cup contraction. The retained bond contributes a quarter of the coarse staggered density after removing the constant and uniform bond sum, which have zero vacuum-to-excitation matrix element.

We fitted one real angle per layer on **8 to 16 strands only**. The first objective maximises squared vacuum overlap. The joint fit starts there. For each of $\xi=\Omega_L,\psi_L$ it adds the loss
$$
1-\|\Pi_\xi V\xi\|^2+\|(H_{2L}-E_\xi)V\xi\|^2/g^2 ,
$$
where $H_{2L}$ here counts strands, $E_\xi$ and $\Pi_\xi$ are the target fine energy and band projection, and $g$ is their fine staggered gap. Both staggered bands resolved as one dimensional at every pair tested. The last check uses the analogous state from $\sum_j e^{4\pi ij/L}P_j$ acting on the coarse vacuum, scored on the corresponding fine band. This momentum-two check never enters either fit. It carries no identification with a continuum stress tensor.

In the tables $F^2$ is weight in the target band. The residual $R_\xi=2L\|(H_{2L}-E_\xi)V\xi\|$ uses no velocity normalisation. Here are all joint fits on the largest test, **14 to 28 strands**. Row zero uses $J$ alone.

| Layers | Vacuum $F^2$ | Staggered $F^2$ | $R_\Omega$ | $R_\psi$ | Momentum-two $F^2$ | Signed ratio |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0.154800 | 0.145861 | 129.1164 | 129.7088 | 0.086746 | 0.250000 |
| 4 | 0.984260 | 0.959109 | 9.0121 | 11.6357 | 0.891310 | 0.525413 |
| 8 | 0.995614 | 0.997596 | 4.5382 | 3.7307 | 0.964519 | 0.527541 |
| 16 | 0.997534 | 0.998656 | 3.5709 | 2.9819 | 0.975382 | 0.526985 |
| 24 | 0.999425 | 0.999214 | 1.7086 | 1.7551 | 0.987825 | 0.532194 |
| 32 | 0.998154 | 0.999077 | 2.9445 | 2.3249 | 0.978400 | 0.538357 |

For comparison, fitting 24 layers to the vacuum alone gave $0.999054$, $0.982890$ and $0.927030$ for the three weights, with $R_\psi=6.3325$. The joint 24-layer run had the smallest residuals on the largest test. We chose to show it across sizes **after** seeing the results.

| Strands | $R_\Omega$ | $R_\psi$ | Signed ratio | $a_{2L}/a_L$ |
|---|---:|---:|---:|---:|
| 8 to 16, fit | 0.6144 | 0.7687 | 0.551048 | 0.562161 |
| 10 to 20 | 0.9693 | 1.0255 | 0.540756 | 0.553723 |
| 12 to 24 | 1.3384 | 1.3788 | 0.535365 | 0.549685 |
| 14 to 28 | 1.7086 | 1.7551 | 0.532194 | 0.547515 |

The dimension $7/8$ in the [F1 comparison](fibonacci-tree.md#comparator) would give $2^{-7/8}\simeq0.545254$ asymptotically. The direct finite reference is a separate measurement. The weights can be near one while the rescaled residuals grow. The fit allows information to travel around these small rings.

With NumPy and SciPy, the first command replays the saved 24 angles and the second refits all depths.

~~~
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 -B -m scripts.golden_wavelet --replay --test 10 12 14 --levels 24
python3 -B -m scripts.golden_wavelet --transport --test 10 12 14 --depths 4 8 16 24 32 --levels 24 --maxiter 120
~~~

The eigensolver uses the first 24 levels counted with multiplicity, discards the highest group in a truncated window, and uses the [F1 thresholds](../scripts/golden_chain.py). The vacuum fit starts from seed 21. Both passes use L-BFGS-B with analytic gradients. Both reached the 120-iteration limit at 16, 24 and 32 layers. No optimality follows, and refitting can depend on numerical libraries. Replaying the saved rounded angles gave the displayed precision throughout.

## 6. What is still needed

With empty inserted details, [W17](faithful.md) precludes norm convergence at bounded spread. For a single local test [W57](seam-derivatives.md) forces spread at least of order $\sqrt{\log L/\log\log L}$ if the infidelity decays as a power of $L$. For the gates of §3, [W58](seam-conditioning.md) forces this order of depth even to keep a positive fraction of the vacuum. It includes a [finite comparison](seam-conditioning.md#diagnostics) with the best possible coarse input. A finite fit does not prove a summable transport error, a bound on the rescaled Hamiltonian, or the Virasoro relations for the nearest-neighbour sum.
