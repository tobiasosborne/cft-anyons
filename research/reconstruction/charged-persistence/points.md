# Can a shrinking mark distinguish phases on every low band?

*23 December 2026. Working proposal by GPT-6.3 Astra for independent review. AC-T, point marks. No claim of novelty or acceptance.*

**Problem.** Given a sequence of positive self-turned transfers on ordinary multiplicity spaces with bounded heat, suppose a bounded mark on a vanishing fraction of a ring has a nonzero matrix element between a chosen vacuum and its orthogonal complement at bounded levels. Can the mark be changed into a finite set of actual local projections whose mixed labels have negligible weight at the scale of that ring?

**Approach.** PR166 DP4 controls two diagonal displacements. PR166 DP1 then gives a disk across equal time away from coincident points. Positivity of the thermal trace bounds that disk uniformly, independently of the separation. A Fourier coefficient argument forces a bounded point mark to preserve every energy eigenspace. For a mark even or odd under reflection, the equal-time trace is convex up to a sign in the spatial displacement. Analyticity at half a period removes a possible cusp. The remaining leakage can be removed by averaging translates, after which spectral projections are available. No assumption of the multiplicativity of raw limits is made.

## 1. Data

**Named inputs.** For $i=1,2,\ldots$ let $G_i\ge0$ be a gate on $V\otimes V$ with a fixed symmetric standard cup on a fixed finite-dimensional Hilbert space $V$. Assume $S(G_i)=G_i$. Use the same gate at every vertex of a given checkerboard, on all even circumferences at least four. Write $S_{i,n}$ for the positive inside-square-root sandwich on $V^{\otimes2n}$. Let $m_i=4b_i$ with $b_i$ even, $m_i\to\infty$. Write $m=m_i$ within each term. Suppose that there are real $f'_i$, a size $n_0$ and $W<\infty$ independent of $i$ with
$$
 \log\|S_{i,n}\|\ge f'_i n,\qquad
 e^{-f'_i n^2}\operatorname{Tr} S_{i,n}^{\,n}\le W
 \quad(n\ge n_0,\ n\ \text{even}).
 \tag{1}
$$
In the application $f'_i$ is twice the original bulk limit. The rates themselves need not be common. At the tested size set
$$
 T_i=S_{i,m}/\|S_{i,m}\|,\quad
 E_{i,r}=-m\log\mu_{i,r},
$$
where $\mu_{i,r}$ lists the eigenvalues of $T_i$ in decreasing order with multiplicities, assigning $+\infty$ to the levels of zeros or missing entries. Let $U_i$ be translation by one **cell**. Denote the reflection of a Hermitian spatial mark in the centre of its block by $\theta$. It is the mirror of AT5, given on such a mark by the cup transpose with reversed spatial positions. It preserves positivity, real functional calculus of self-adjoint elements, and reflects a translate to the opposite translate.

**Imports.** Use PR166 DP1(i) for two strips and DP4 for separate finite-size analytic estimates. The scalar specialisation and uniformity for varying faces are specified in AT8 below. The Fourier positivity argument is related to PR137.1 ⟨1⟩5–6, where the state is a vacuum. Here a trace with all the finite levels is essential. The moment comparison at equal times refers to the same lattice products as in AT5–AT7, SHA-256 `0c6ca751596f0471e04b0ce5aff1ea82b1104b688451becb59878cf101903efc`.

## 2. Two-point limits

Let $x_i=x_i^*$, $\|x_i\|\le1$, supported on $o(m_i)$ consecutive cells. Place a reference copy at the centre of one of the tested blocks. Suppose $\theta x_i=\sigma x_i$ with a common $\sigma\in\{1,-1\}$. Use an orthonormal simultaneous eigenbasis of $T_i,U_i$, writing the shift eigenvalues as $e^{2\pi i k_{i,r}/m_i}$ with $k_{i,r}\in\mathbb Z$. The outside index $i$ never denotes a lattice site.

For integers $l,t$ with $0\le t\le m$ set
$$
 C_i(l,t)=\operatorname{Re}\operatorname{Tr}
       \big(T_i^{m-t} U_i^l x_i U_i^{-l} T_i^t x_i\big).
 \tag{2}
$$
At $t=0,m$ the zero-th power is the identity even on the kernel. Extend periodically in both arguments. We use limits along **even** $l$ and **even** $t$.

**Output AT8.** There is a subsequence along which $E_{i,r}\to E_r\in[0,\infty]$ at every rank. On the Hilbert space with orthonormal basis the ranks having $E_r<\infty$, put $D e_r=E_r e_r$. Then $e^{-\alpha D}$ has finite trace for all $\alpha>0$. Along this subsequence the entries of $x_i$ on the finite ranks converge to those of a Hermitian contraction $X$. It commutes with $D$, and all its nonzero entries have $k_{i,r}-k_{i,s}\equiv0\bmod(m_i/2)$ eventually for the corresponding pair. In particular every even translate has the same limit on finite ranks. For any even $l_i$ with $l_i/m_i\to s\notin\mathbb Z$,
$$
 C_i(l_i,0)\longrightarrow \operatorname{Tr}(e^{-D}X^2).
 \tag{3}
$$
This last statement is an equal-time correlation assertion. It does not assert convergence of arbitrary products of weak compressions.

**⟨1⟩1.** There are bounds, uniform in $i$, on heat traces at each fixed aspect and on the two separate analytic readings of (2) when separated in both diagonal coordinates.

> **⟨2⟩1.** For each fixed $\alpha>0$, $\operatorname{Tr} T_i^{\alpha m}$ is uniformly bounded for all sufficiently large $i$.
>
> **Proof.** Scale each gate by $e^{-f'_i/2}$ so the area factor is removed. By (1) the unnormalised square traces at late sizes are at most $W$ and the top at least one. For a time at least the circumference, the comparison of sums of positive powers gives $\operatorname{Tr} S_{i,n}^{\,t}\le W^{t/n}$ in this scaling. Use the ordinary torus turn to interchange two even sides when $t\le n$, then interpolate real times by log convexity between neighbouring even times. This gives bounds depending only on the aspect interval and $W$. Normalising by the top at $m$ only decreases them.
>
> **⟨2⟩2.** On the square of side $m$, displacing the second mark by $2a,2b$ lattice units in the two coordinates $\xi=t+x,\eta=t-x$ changes $(l,t)$ by $(a-b,a+b)$. On a rectangle of such displacements with both shadows separated modulo $m$ by at least $\delta m$, the complex trace before its real part in (2) has the bounds of PR166 DP4 in either variable with the other fixed. They are uniform in $i$ for each $\delta>0$.
>
> **Proof.** The proof of PR166 DP4 applies to ordinary tensor contractions using just one trace. To detail its hypotheses, the change of reading in Lemma R(a) is an equality here because contracting a scalar tensor network uses the same edge pairings after the change of basis for the two periods. Lemma R(b) uses the cup and $S(G_i)=G_i=G_i^*$, giving Hermitian diagonal rows. In Lemma R(c) the diagonal square trace is bounded by the trace with the half-period shift removed by the unitary shift and positivity. The required bounded-aspect estimates are precisely ⟨2⟩1 before normalising by the top. The other diagonal rectangles use powers of the positive square of the diagonal row and the scalar turn. Lemma S uses the two reflected Hilbert–Schmidt norms and these same bounds for its bounded-aspect rectangles, with constants controlled by $W,\delta$ and no inverse of a gate. In DP4 ⟨1⟩1–2 the strips therefore have bounded Hilbert–Schmidt norms and the even free powers give the two separate holomorphic bounds by the positive square of the Hermitian row. The minimum sizes of these rectangles are a fixed positive fraction of $m$ once the separation is fixed, hence exceed $n_0$ for large $i$. No nontriviality of a category, common face across $i$, or simplicity of a ground is used in those steps. The normalisation in (2) multiplies the area-normalised amplitude by a fixed scalar at most one for each $i$, independently of the displacements.
>
> **⟨2⟩3. QED.** For the real part on the real grid, take the half-sum of an extension and its conjugate at the conjugate argument. The same bounds hold. Use ⟨2⟩1–2.

**⟨1⟩2.** Extract the levels and matrix entries in the statement. After a further subsequence, for every pair with $E_r,E_s<\infty$ and $X_{rs}\ne0$ the difference $k_{i,r}-k_{i,s}$ has an eventually constant representative $k_{rs}\in\mathbb Z$ modulo $m/2$.

> **⟨2⟩1.** The ordered levels have a subsequence converging rank by rank, with summable heat tails at each positive aspect. The entries of the marks converge on a further diagonal subsequence to a Hermitian contraction.
>
> **Proof.** By ⟨1⟩1 at half the aspect, $e^{-\alpha E_{i,r}}\le C(\alpha)/r^2$, which bounds the tails uniformly. Use compactness of the extended nonnegative line and of bounded entries, on countably many coordinates. The norm bound follows by testing finite matrices against finite vectors.
>
> **⟨2⟩2.** For every real $\zeta>0$ small enough, the total weight of pairs with $|\widetilde k_{i,rs}|\ge1/\zeta$ is at most $C\zeta$ for large $i$, with
> $$
> \widetilde k_{i,rs}\in(-m/4,m/4]\quad\bmod m/2,\qquad
> w_{i,rs}=e^{-(E_{i,r}+E_{i,s})/2}|(x_i)_{rs}|^2 .
> $$
>
> **Proof.** At time $m/2$ the two diagonal shadows are separated by nearly half a circumference at zero spatial shift. Cauchy's estimate in ⟨1⟩1 gives $|C_i(2j,m/2)-C_i(0,m/2)|\le C(2j/m)$ for $0\le2j/m\le\zeta$ with a common $C$. Average over $0\le j<J$, $J=\lfloor\zeta m/2\rfloor$. In the eigenbasis the difference from the zero shift is a sum with weights $w_{i,rs}\ge0$ of $1-\cos(4\pi j\widetilde k_{i,rs}/m)$. For the stated frequencies the mean complex exponential has modulus at most $(J|\sin(2\pi\widetilde k_{i,rs}/m)|)^{-1}\le2/3$ for all large $i$, using $|\sin y|\ge2|y|/\pi$ for $|y|\le\pi/2$. This gives the bound.
>
> **⟨2⟩3. QED.** If the limiting weight of a pair is positive, ⟨2⟩2 bounds its frequency difference eventually by taking $\zeta$ sufficiently small. Extract a further common subsequence of these bounded integers. Entries with zero limiting weight make no contribution below.

**⟨1⟩3.** For even $l/m\to s$ in the sense that $l$ is even and $l/m\to s$, and even $t$ with $t/m\to y\in(0,1)$, the limits of (2) are
$$
 C(s,y)=\sum_{r,j} |X_{rj}|^2
       e^{-(1-y)E_r-y E_j}\cos(2\pi k_{rj}s).
 \tag{4}
$$
Use only finite ranks and assign arbitrary frequencies to zero entries. The series extends continuously to $0\le y\le1$ with equal values at the endpoints. It is even in $s$ and in $y$ modulo one.

**Proof.** Expand (2) in the eigenbasis and use ⟨1⟩2. For $y$ in an interior compact interval the two heat factors have uniform trace tails. At either endpoint the *limit series* is still dominated absolutely by $\sum_{r,j}|X_{rj}|^2(e^{-E_r}+e^{-E_j})\le2\operatorname{Tr}e^{-D}$ by contractivity. Pair the terms $r,j$ and $j,r$ to obtain the symmetries. The value in (4) at $y=0$ has not yet been identified with the equal-time lattice limit.

**⟨1⟩4.** For $d=\operatorname{dist}(s,\mathbb Z)>0$ the equal-time lattice limit is $C(s,0)$. There is an absolute constant $C_0$ with
$$
 |C(s,y)-C(s,0)|\le C_0 W (y/d)^2\qquad (0<y\le d/32).
 \tag{5}
$$

> **⟨2⟩1.** In real displacement variables $\alpha,\beta$ on $(-d/4,d/4)^2$ the limit is a continuous function, with bounded separate holomorphic extensions to the two vertical strips in PR166 DP1.
>
> **Proof.** Centre the lattice pattern at time zero with even displacement $l$ nearest $s m$. Displacements $2a,2b$ as in ⟨1⟩1, divided by $m$, retain separation at least $d/2$ for large $i$ on the stated rectangle. On each smaller closed rectangle the two bounds in ⟨1⟩1 and Cauchy estimates give uniform Lipschitz bounds on the grid, using one coordinate at a time. Take an accumulation function there by a diagonal subsequence on rational points and equicontinuity. For fixed real $\beta$ use grid approximants converging to it and take a bounded holomorphic limit in $\alpha$ on compact subsets of its strip by Cauchy estimates and a diagonal selection. It agrees with the accumulation function by equicontinuity on the grid. The same holds for the other variable, with bounds independent of the smaller rectangle by ⟨1⟩1. At all points with $(\alpha+\beta)/2\ne0$, even spatial and time grid approximants are available by choosing $a,b$ of the same parity. Their limits are (4) at the displaced position and time. Thus the continuous limit is unique also across equal time, by density, and agrees with (4) there. This includes the original sequence of equal-time grid values at $l$, or at any even $l$ with $l/m\to s$.
>
> **⟨2⟩2.** For the complex time displacement $y$ the function at $s$ extends across zero to $|y|<d/16$, with bound $2W$.
>
> **Proof.** Apply PR166 DP1(i) with all four distances $d/4$ and put $\alpha=\beta=y$. In that disk each ratio in its formula for $\tan\chi$ is at most $\sinh(\pi/8)/\cos(\pi/8)<1$. This gives a holomorphic extension across zero. Its a priori bound may depend on $d$. In the right half of the disk it agrees by uniqueness with the series (4) at complex $y$, whose modulus is at most $2\operatorname{Tr}e^{-D}\le2W$ by the dominating series of ⟨1⟩3. In the left half use (4) at $1+y$. Continuity gives the same bound on the separating diameter.
>
> **⟨2⟩3. QED.** The real time-even symmetry makes the linear coefficient zero. Bound the Taylor coefficients by Cauchy on the disk of ⟨2⟩2 and sum the terms of degree at least two for $|y|\le d/32$. This gives (5) with an absolute constant.

**⟨1⟩5.** $X$ commutes with $D$.

> **⟨2⟩1.** $\int_0^1 |C(s,y)-C(s,0)|\,ds=o(y)$ as $y\downarrow0$.
>
> **Proof.** Fix $K>32$. On $d\le K y$ use uniform continuity of (4) for a bound $o_K(y)$ on the integral. On $d>K y$ integrate (5) for an upper bound $2 C_0 W y/K$. First take $y\downarrow0$ and then $K\to\infty$.
>
> **⟨2⟩2. QED.** Every cosine Fourier coefficient of $C(s,0)-C(s,y)$ is a sum of nonnegative contributions. For each unordered pair of distinct ranks the factor multiplying $|X_{rj}|^2\cos(2\pi k_{rj}s)$ is
> $$
> e^{-E_r}+e^{-E_j}
>  -e^{-(1-y)E_r-yE_j}-e^{-(1-y)E_j-yE_r}.
> $$
> It is nonnegative by convexity and, divided by $y$, tends to $(E_j-E_r)(e^{-E_r}-e^{-E_j})$, strictly positive for different energies. The absolute value of each Fourier coefficient is $o(y)$ by ⟨2⟩1. No such nonzero matrix entry between different energies is possible.

**⟨1⟩6.** The function (4) is constant also in $s$.

> **⟨2⟩1.** It is independent of $y$, and differentiable at $s=0$ with derivative zero.
>
> **Proof.** Independence follows from ⟨1⟩5. At $y=1/2$ use ⟨1⟩1 on a fixed small displacement rectangle around $s=0$ and apply the separate extension argument of ⟨1⟩4 ⟨2⟩1 there. PR166 DP1(i) on $\alpha=-\beta$ gives analyticity near zero. The derivative vanishes by evenness.
>
> **⟨2⟩2.** On the open interval $0<s<1$, $\sigma C(s,0)$ is convex.
>
> **Proof.** At two nonoverlapping copies of the mark in the same time row, cut strips of equal width $k_i=o(m)$ centred on the two copies. In the spatial reading the two marked operators coincide, say $Y$, and $Y^*=\sigma Y$ by the reflection assumption. The empty periods have a positive sandwich $R$, as in AT5 ⟨1⟩1. Up to the positive scalar of (2),
> $$
> \sigma C_i(l,0)=\operatorname{Tr}Y R^{l-k_i}Y^*R^{m-l-k_i}
> $$
> when $k_i<l<m-k_i$. In an eigenbasis of $R$ this is a sum of exponentials in $l$ with nonnegative coefficients, allowing zero bases to be dropped on the open interval. Convexity at the even lattice points passes to the limit at every interior triple by ⟨1⟩4.
>
> **⟨2⟩3. QED.** At the two ends of the interval the one-sided derivatives agree and are zero by ⟨2⟩1 and periodicity. The convex function in ⟨2⟩2 is therefore constant.

**⟨1⟩7. QED.** At $y=1/2$ all coefficients in (4) before the cosine factors are nonnegative. Constancy in $s$ forces every frequency with nonzero weight to be zero. Thus ⟨1⟩2 gives the asserted eventual congruence, and ⟨1⟩4–6 give (3).

## 3. Spectral bins on small blocks

**Inputs.** In addition to §1, fix Hilbert unit top vectors $\Omega_i$ of $T_i$, invariant under the cell shift, and suppose there are Hermitian contractions on $o(m_i)$ consecutive cells with
$$
 \|(P_{[0,L],i}-|\Omega_i\rangle\langle\Omega_i|)\,x_i\Omega_i\|\ge\beta>0
 \tag{6}
$$
for fixed finite $L$, where $P_{[0,L],i}$ is the projection onto levels $E_{i,r}\le L$. There is no reflection condition on these initial contractions. They may be translated into the centre of one block of $b_i$ cells.

**Output AT9.** Along a subsequence there are three projection labels (possibly including zero projections) summing to the identity, supported inside one block on $o(m_i)$ cells, and a common permutation of them under the block mirror. Their mixed domino amplitudes in (2) of AT5 tend to zero in area normalisation. For one of these projections $P_i$,
$$
 0<\lim_i\langle\Omega_i,P_i\Omega_i\rangle<1 .
 \tag{7}
$$
All labels at the different sites of each checkerboard are translates of the same three projections. This assertion concerns the small $m_i$ by $m_i$ torus and (7), independently of the large-torus contour estimate.

**⟨1⟩1.** There is an input to AT8 with $X\Omega$ not proportional to $\Omega$, where $\Omega$ is the first coordinate in the limiting space.

**Proof.** Include $\Omega_i$ as the first member of the simultaneous basis. Pad the initial mark symmetrically in the centre of its block, allowing an extra cell for parity. Take its mirror-even and mirror-odd parts $(x_i\pm\theta x_i)/2$. At least one retains (6) with $\beta/2$ by the triangle inequality. Pass to a subsequence with a fixed sign, writing $x_i$ for the selected part. Apply AT8. By (1) at most $W e^L$ ranks enter the interval $[0,L]$. Pass to a further subsequence where this count is constant. These ranks all have finite limiting levels, so (6) with the reduced bound gives the claim.

**⟨1⟩2.** There are Hermitian contractions $Y_i$ on $o(m_i)$ cells, of the same mirror sign as $x_i$, such that $Y_i$ and *any even translate* converge strongly on every finite-energy input to $X$ in the ordered comparison.

> **⟨2⟩1.** Fix $k\ge1$. Average $2k+1$ even translates of $x_i$ with shifts $l_{j,i}$ for $-k\le j\le k$, $l_{-j,i}=-l_{j,i}$, $l_{0,i}=0$ and $l_{j,i}/m_i\to j/(100 k^2)$. Write the result as $Y_{i,k}$. Then the finite-rank entries of these averages tend to those of $X$, and
> $$
> \limsup_i\operatorname{Tr}T_i^{m_i}Y_{i,k}^2
> \le \operatorname{Tr}e^{-D} X^2 + \frac W{2k+1}.
> $$
>
> **Proof.** The shifts are on distinct arcs for large $i$ at fixed $k$ since the original supports are shrinking. All fit well inside the block. The entries converge by the congruence in AT8. In the expansion of the trace of the square, each distinct pair and its reverse combine into twice the real part of an equal-time correlation at nonzero limiting separation. Apply (3). Each of the $2k+1$ diagonal terms costs at most $W$ by (1). The symmetric placement preserves the mirror sign.
>
> **⟨2⟩2.** Choose $k=k_i\to\infty$ sufficiently slowly and $Y_i=Y_{i,k_i}$ so that the width divided by $m_i$ tends to zero, the finite-rank entries converge, and $\limsup_i\operatorname{Tr} T_i^{m_i}Y_i^2\le\operatorname{Tr}e^{-D}X^2$.
>
> **Proof.** For each fixed $k$ choose an initial index after which the supports are inside distance $m_i/(20k)$ of the centre, the displayed bound of ⟨2⟩1 holds up to $1/k$, and the errors of the first $k$ finite-rank entries in an enumeration are at most $1/k$. Increase the initial indices as necessary. Use these successive choices in consecutive ranges. If only finitely many entries are available use all of them once $k$ exceeds their number.
>
> **⟨2⟩3. QED.** Embed the ordered finite bases in one $\ell^2$, extending operators by zero on the exterior coordinates. On each coordinate $e_j$ with $E_j<\infty$, the lower limit of $\|Y_i e_j\|^2$ is at least $\|X e_j\|^2$ by the converging entries. The trace bound of ⟨2⟩2 forces equality of the limits for every such $j$. Otherwise on a subsequence the excess at one index would persist with positive weight $e^{-E_j}$, while every finite partial sum at other indices gives its lower bound. Thus convergence holds in norm on each such vector, and by contractivity on the limiting space. Under an arbitrary even translate the column norms are unchanged and the nonzero limiting entries are unchanged by AT8. The same proof applies.

**⟨1⟩3.** Choose $s\in(0,1)$ with neither $s$ nor $-s$ an eigenvalue of $X$ and such that the bins $[-1,-s),[-s,s],(s,1]$ have at least two nonzero weights in the spectral measure of $\Omega$ for $X$.

**Proof.** By AT8, $X$ preserves each finite-dimensional energy eigenspace. Its eigenvalues form a countable set and $\Omega$ lies in the finite-dimensional kernel of $D$. Its spectral measure is not a single atom by ⟨1⟩1. Choose a separating positive threshold avoiding the countably many forbidden values, using a threshold below both absolute values if the two differing atoms have opposite signs and the same absolute value.

**⟨1⟩4.** Use the three spectral projections of $Y_i$ on these bins as the three labels. They have the claimed support, mirror permutation and probability (7). On every finite-energy input they and any even translates converge strongly to the corresponding spectral projections of $X$.

**Proof.** By ⟨1⟩2 the same strong convergence holds for any polynomial, by induction since $X$ maps the limit space to itself. Approximate a continuous function uniformly on $[-1,1]$. For a bin, approximate its indicator by a continuous function taking values in $[0,1]$ and agreeing away from shrinking neighbourhoods of the endpoints $\pm s$. The squared error on a fixed vector is bounded by the expectation of a continuous majorant supported on slightly larger neighbourhoods. Its limit tends to zero by ⟨1⟩3. This proves the claimed convergence, including the case of a kernel on the original finite space. The projections are functional calculus inside the local algebra, hence have the same support bound. The symmetry $\theta Y_i=\sigma Y_i$ preserves the central bin and either preserves or interchanges the outer bins. Use ⟨1⟩3 for (7).

**⟨1⟩5. QED.** Consider any mixed reflected domino pattern on the square of side $m_i=4b_i$. There are four columns of blocks and four marked time slots. Every displacement from a reference column is a multiple of the even $b_i$. At each time the product of its finitely many translated labels converges strongly on the comparison space to the corresponding product of bin projections by ⟨1⟩4. Between consecutive slots the factor $T_i^{b_i}$ converges in trace norm to $e^{-D/4}$, by the heat tails of AT8 ⟨1⟩2. Thus the trace tends to the trace of the product on the limiting space, by truncating each heat factor to finitely many ranks before taking the limit. The bin projections commute with $D$ and with one another. Two different specified labels occur somewhere in the repeated pattern, so their product vanishes. Restoring area normalisation multiplies by $(\|S_{i,m_i}\| e^{-f'_i m_i})^{m_i}\le W$ by (1). There are only finitely many tile patterns, so their maximum tends to zero.

**Scope.** The result derives the finite mixed-tile hypothesis of AT5 from a bounded shrinking mark with one low matrix element. The argument does not give a rate at finite size, and does not infer a commutation statement for arbitrary lattice products. It uses separate holomorphic bounds in a two-point calculation only, and the place of the thermal trace in that calculation is essential.
