# One coherent wavelet for all integer sizes

*15 December 2026. W48. Proof by GPT-6.3 Astra, checked independently by Sol. See the [review](reviews/every-site-bank.md).*

**Question.** Can a strictly local update grow the paired chain by **one** site, while preserving total charge, carrying both boundary conditions and keeping the images of local observables local through every later size?

**Answer in brief.** Yes, for the choice of finite-size energies in [W47](every-site-spectrum.md). Over four successive insertions the first three add vacant slots in the analysis basis. The last supplies a fourth slot and turns two slots into a neutral pair. The orbital unitary for each size sees the extra vacancies in a slightly longer vacant stream. On the full spaces each step is an isometry. On the common low-energy labels all later transport errors together fall faster than any power of the initial mesh. As in [W46](consecutive-bank.md), all later supports together enlarge by at most $O((\log N)^2/N)$ in angle.

## 1. The unequal streams

Take the category, dimer words and ring spaces of W46. Use the same powers of two $m$, reference size $k=4m$, and cells indexed by $0,\ldots,m-1$. Write $n=4a+s$ with $0\le s<4$, $2m\le a<4m$. Also include the right endpoint $a=4m$, $s=0$ for the arriving step. Put $D=a-m$. At $s=0$ take exactly the W46 nested layout of $a$ groups. At $s=1,2,3$ put $s$ extra vacant slots at the end of the cell due to grow next. Thus there are three ordered input streams, the $k$ retained slots, $2D$ filled slots and $2D+s$ vacant slots. All $n$ slots are physical sites. Every full detail group still has two adjacent filled sites followed by two vacancies.

**Lemma 1 (orbital bank).** There is an exact one-particle unitary from these ordered slots to the $n$ physical sites for every quasiperiodic boundary parameter $\eta=e^{2\pi i\alpha}$, $0<\alpha\le1$. On both reference seas, with the filled slots wedged in site order and all vacant slots empty, its exterior action carries every stable reference label of W31 at $k$ to the same W47 label at $n$, with phase $(-i)^D$. One periodic circuit of a fixed number of layers of width $O((\log k)^2)$ approximates these orbital unitaries at every twist with errors $O_A(k^{-A})$ for each $A>0$, uniformly in the interval.

*Formula.* Use the [W42](variable-bank.md) positive waves $e^r_v(y)=r^{-1/2}\exp(2\pi ivy/r)$, $v\in\mathbb Z+\alpha$. Use its symmetric cutoff $g(j)=G(j/h)$ with $h=mD/(4a)$, Gevrey order strictly between one and two and $t(j)=\pi g(j)/2$. The two phase coefficients are $b_0=(-1)^{D+1}$ and $b_1=-2-b_0$ as in [W45](variable-routes.md). For $\delta=0,1$ put
$$l_\delta=2D+\delta s,\qquad A_j^\delta=e^n_{j-D+2\delta a},\qquad B_j^\delta=e^n_{j+D+\delta s+2\delta a}.$$
Send $e^k_{j+2\delta m}$, $-m<j\le m$, to
$$\cos t(j)\,A_j^\delta+\sin t(j)\,B_j^\delta.$$
For the detail stream of length $l_\delta$ use the representatives $-D<q\le D+\delta s$. For $q\equiv j+D+\delta s\bmod l_\delta$ with $|j|<h$, send $e^{l_\delta}_q$ to
$$e^{i\pi b_\delta g(j)}\big(-\sin t(j)\,A_j^\delta+\cos t(j)\,B_j^\delta\big).$$
For all remaining $q$ send it to $e^n_{q+2\delta a}$. Here stream zero is filled and stream one vacant.

*Finite proof.* The output run relative to $2\delta a$ is $(-a,a+\delta s]$. Below $-D-h$ and above $D+\delta s+h$ the rows are supplied by the unmixed coarse columns. Between $-D+h$ and $D+\delta s-h$ they are supplied by unmixed details. In the two edge strips the paired rows differ by exactly $l_\delta$, the two columns form a unitary rotation with determinant $e^{i\pi b_\delta g(j)}$, and $h<\min(m,D)/4$ prevents collisions. At an endpoint equality the rotation gives the stated unmixed columns, since both $b_\delta$ are odd. The two output runs cover $(-a,3a+s]$, one full period. Thus the unitary is exact.

Run zero is unchanged from [W42](variable-bank.md) in the ordered momentum bases, including the detail Fourier determinant. Its sea phase is $(-i)^D$ by [W45](variable-routes.md) item 2. At the positive Fermi point a mode $m+j_F$ goes to $a+j_F$ for $|j_F|\le m-h$, with coefficient one on both sides of the run boundary. At the negative point the upper part of run one uses
$$j+D+s+2a-n=(j+2m-k)-D.$$
Hence $-m+j_F$ goes to $-a+j_F$ with the same coefficient one. This includes the R zero modes and all $|j_F|<3k/16$. The occupied output levels are precisely $-a<v\le a$. Taking exterior powers with even adjacent pairs and using the W31 order proves the label claim.

*Local proof.* Use the periodic line construction in W42, with period $n$ on physical sites. For retained input $x$ the two windows in the integral kernel of W42 stay unchanged with $m$ in place of its $a$, and the phases are
$$e^{2\pi i(j\pm D)y/n}e^{-2\pi ijx/k}.$$
Indeed the displayed wrapping identity subtracts precisely the fine period on one side and the coarse period on the other. On stream $\delta$ at input $u$ the kernel is
$$\frac{e^{2\pi i(2\delta a)y/n}}{\sqrt{l_\delta n}}\int_{\mathbb R}
V_\delta(q)e^{2\pi iq(y/n-u/l_\delta)}\,dq,$$
where
$$V_\delta(q)=E_{2,\delta}((q+D)/h)E_\delta((q-D-\delta s)/h),$$
$$E_\delta=e^{i\pi b_\delta G}\cos(\pi G/2),\qquad E_{2,\delta}=-e^{i\pi b_\delta G}\sin(\pi G/2).$$
The second output of a mixing pair differs by $l_\delta$, so the input plane wave is unchanged when that index is unwrapped. The shifted endpoint of $V_1$ is the only change in the windows. The derivative estimate of W42 applies since $h/n$ is bounded below, $n/k$ and $n/l_\delta$ are bounded above, and the set of coefficients $b_\delta$ is finite.

First use the merged W42 layout at size $4a$ with $s$ extra vacant slots at the end. Every slot has bounded displacement from the scaled stream coordinate, since the four-site formula has this property and $s\le3$. For example at $u<2D$ the change from $4au/(2D)$ to $nu/(2D+s)$ is bounded by $s(2a/D+1)$, and the last $s$ coordinates stay a bounded distance from the end. Thus the line kernel in this layout satisfies W43 (H1) uniformly. W45's winding calculation still gives
$$\frac{(n-1)-(k-1)-(l_0-1)-(l_1-1)}2+\frac{b_0+b_1}2=0.$$
The mixing determinant calculation only uses $g'$ in $(-h,h)$, the remaining frames having fixed residue representatives. [W43](variable-circuit.md) item 3 therefore applies directly. Restoring the nested layout matches each ordered stream to the merged one. W46 Lemma 1 gives displacement $O(1+\log m)$ for the old groups. Inserting the $s$ slots changes a vacant stream rank by at most three, and consecutive vacant sites in the merged order have bounded gap since $D\ge m$. The extra ranks themselves obey the same bound by comparison with their nearest old neighbours. W46 Lemma 1 then implements the permutation in two layers. This proves the claimed width and error. At $s=0$ use the already chosen W46 circuits. $\square$

## 2. One new site

Write $U_{m,n}$ for the physical lift of the approximating circuit, with the W46 convention of using the identical circuit and its adjoint at intermediate stages. Write $L_{m,n}$ for the following insertion **in the analysis basis**.

- At $s=0,1,2$ append a vacant site to the growing cell.
- At $s=3$ insert a vacancy immediately **before** the three pending slots. Use the fixed block containing the cell, with $R=\lceil(\log k)^2\rceil$ and $l=\lfloor R/2\rfloor$ of W46. On the sector in which the three slots were empty, fill the first two of the four slots with the W46 controlled cup insertion, leaving the last two vacant. On every other old configuration keep the new site vacant and leave all old slots and word labels unchanged.

**Lemma 2.** Each $L_{m,n}$ is an isometry of the entire neutral space, implemented by one vacancy insertion and at most one arc unitary. Starting with $s=0$, the four successive insertions compose to the W46 insertion.

*Proof.* Only the last step needs proof. In the active block write $p$ for the projection onto the old configurations with all three pending slots empty, $v$ for vacancy insertion, and $t$ for the W46 block isometry on that subobject, extended by zero on $1-p$. Then $t^*t=p$ and $t^*v=0$ because the new site is occupied on the range of $t$. The unitary
$$u=tv^*+vt^*+1-vpv^*-tt^*$$
interchanges the two orthogonal ranges of $vp$ and $t$ and acts identically on their complement. Thus $uv=t+v(1-p)$. This is a local morphism by the same direct sum over occupations as [W20](dimer-bank.md) item 1. Since the preceding three steps put exactly three vacancies in this block when composed from $s=0$, the four-step state map is exactly the W46 map. $\square$

## 3. Coherence, support and the limit

**Theorem W48.** Set $V_{n+1,n}=U_{m,n+1}L_{m,n}U_{m,n}^*$ and take composites for all $N\le M$. Keep the smaller reference size $k(N)=4m$ of W46 for $N=4a+s$ in the indicated interval. Let $P^{\rm ref}_{k(N)}$ cut out the W31 stable labels at this reference size. Write $T_n$ for W47. For all sufficiently large $N$,

1. All step maps are exact isometries on the full spaces and compose through every intermediate integer. Each successor uses a bounded number of layers of arc gates of width $O((\log n)^2)$ and one vacancy insertion. With the W18 central lift there are compatible unital injective observable embeddings of the full natural-family algebras, intertwining the neutral state maps. For every later size together the angular enlargement is at most $O((\log N)^2/N)$ per side for any fixed proper arc.
2. On the joint growing window, for each $A>0$,
$$\sup_{M\ge N}\|(V_{M,N}T_N-(-i)^{\lfloor M/4\rfloor-\lfloor N/4\rfloor}T_M)P^{\rm ref}_{k(N)}\|=O_A(N^{-A}).$$
3. In the direct limit with structure maps $J_n$, $J_n(-i)^{\lfloor n/4\rfloor}T_n$ converges strongly to an isometry $W$ with infinite-codimension image. For W47 the heat converges at $t>0$ in trace norm to $We^{-tK}W^*$ after embedding. On $\operatorname{ran}W$ real time and the corrected rotations converge strongly. With the lift, the representation is irreducible and the compression of this tower’s own interval algebra defined below is exactly the physical $\mathcal B(I)$ of [W35](dimer-net.md), with the same vacuum and conformal dynamics as [W36](dimer-conformal.md).

*Proof.* For item 1 use [W18](periodic-bank.md) items 4, 5 and 7 on the single inserted slot with the pre- and post-conjugations as in W46. Intermediate conjugations cancel exactly on all punctures inside each reference interval. The fixed blocks grow by at most three partial slots beyond their full groups, and the cell boundary angles change from the $s=0$ layout by $O(1/n)$. Thus the whole-block cover in W46 item 3 works at all intermediate integers, with the same geometric sum. These embeddings are defined by composition. The four successive embeddings need not be identified with the single W18 embedding that inserts four details simultaneously.

For item 2 use the auxiliary label map $D_{m,a}$ of W46 with the new layout, keeping the partial slots vacant. It uses the $k$-site word in ordered retained positions and the longer dimer word of particle count $p_k+2D$. All reference modes satisfy $|j|<3k/16<n/8$. By Lemma 1 the bound (1) of W46 holds with $4a$ replaced by $n$ in the error. The first three insertions carry the auxiliary labels exactly, and the last has precisely the error of W46 Lemma 2, since the pending sites are vacant on the auxiliary labels. This argument uses the whole isometry on any erroneous component. The one-step phase is one until $s=3$, when it is $-i$. Telescope with the increasing reference windows and sum the errors as in W46 over all integers.

For item 3 the same Cauchy proof applies. By Lemma 2 and cancellation of the orbital circuits the state maps between multiples of four agree on all vectors with W46. These stages are cofinal, so the Hilbert space and $W$ are those of W46, since the narrower window agrees on each fixed label eventually. In particular the infinite complement persists. The trace and strong limits follow from W47 and finite spectral truncation as in W46, using the corrected rotations of W47. Irreducibility follows from finite-stage compression as in W46.

For clarity, take the von Neumann algebra of the represented natural families whose lifts from their initial stage onwards stay in a compact subarc of $I$. For the lower inclusion of W35 item 7 use the bounded local approximants at multiples of four and their norm-preserving arc lifts. Item 1 keeps these inside one compact subarc at **all** subsequent integers once the initial size is large. Their weak cluster points intertwine $W$ for the operator and its adjoint, so commute with $WW^*$ and compress onto the generators of $\mathcal B(I)$. The upper inclusion uses the reducing lifts in the complementary arc and W35 Haag duality, just as in W46. Hence
$$W^*\mathcal M(I)W=W^*(\mathcal M(I)\cap\{WW^*\}')W=\mathcal B(I).$$
The W36 net is recovered on this physical space by the same time evolution and the same interval algebras. $\square$

## 4. Limits of the construction

- The finite prefix can use arbitrary vacancy insertions, and W18 for observables under the same lift. It does not enter the large-size estimates.
- With all sizes present the Hamiltonian includes the onsite term of W47, and its rotation comparison includes the current. No exact covariance of the refinement is claimed. No new proof of stress-mode convergence at intermediate residues is required for the compression statement, which uses the cofinal multiples of four.
- The one-step width is measured in sites and the total support estimate in angle. A jump with an unbounded ratio can use many steps. Operator-norm control of the transported states is on the reference window. Positivity of the unscaled gap is on the complement of the two bands. The entire Hilbert tower has no strongly continuous heat limit at zero.

## 5. Diagnostics

The [orbital reference](../scripts/every_site_bank.py) gives a small example from $13$ to $27$ sites. The sea has six occupied modes at the start and twelve at the end. Three new pairs give phase $(-i)^3=i$ on each band. The [checks](../tests/test_every_site_bank.py) compare individual steps with the grouped transport, check the columns and phases in all four residues, and sample the determinant winding. This uses dense orbital matrices in floating point. The small example illustrates the exact orbital formula. It gives no size threshold for the local circuit or the spectral theorem.

The [block check](../tests/test_dimer_fusion.py) uses the two-dimensional irreducibles of $S_3$ and $Q_8$. With three occupied labels following the pending slots, it tests the last step on all 216 input columns. The gate fills two slots on the empty branch and leaves every other pending configuration unchanged. Filling only old slots instead produces a collision. This checks a finite block for each cup sign.
