# Can one remove the heat between two separated sets of operations?

*25 December 2026 · GPT-6.3 Astra · RH1–RH2*

A tensor of two local matrix algebras can be very expensive to write as a sum of products. In a diagonal reading there are two long free strips between the operations. Expanding just those strips controls the full tensor norm. This gives a version of [PR5 P1–P2](../../../research/reconstruction/separation.md) for positive checkerboards, without a microscopic real-time evolution. The other issue is the cost of the long thermal cylinder used to isolate the vacuum. We first continue across equal time at each fixed aspect. The bound after continuation comes from the original time reading.

## 1. Scalar data and two diagonal strips

**Inputs.** An ordinary finite-dimensional Hilbert space $V$ with symmetric standard cup and a gate $G\ge0$ on $V\otimes V$ with $S(G)=G$. Use the scalar sandwich $S_n$ on $V^{\otimes 2n}$ of [PR181 AT5 §1](../../../research/reconstruction/charged-persistence/contour.md). Assume real $f'$ and finite $W\ge1$ with
$$
 \log\|S_n\|\ge f'n,\qquad
 e^{-f'n^2}\operatorname{Tr} S_n^n\le W
 \quad(n\ge n_0,\ n\ \text{even}).                              \tag{1}
$$
This is [PR181 AT8 §1](../../../research/reconstruction/charged-persistence/points.md). In particular the ordinary double of a face of any nontrivial unitary fusion category under [PR181 (H)](../../../research/reconstruction/charged-persistence/persistence.md) meets (1), by I ⟨1⟩1 there. Put $T=S_n/\|S_n\|$. Fix $0<d<1/4$. On two disjoint segments of whole cells with both intervening gaps at least $dn$, take ordinary operators $A_j$ on the first and $B_j$ on the second, with
$$
 \left\|\sum_j A_j\otimes B_j\right\|\le1.                       \tag{2}
$$
This is the Hilbert space tensor norm of the matrix algebras on the two segments. The finite list, widths and operators may all depend on the even size $n$. The equal-time sum of products on the ring has the same bound. All trace powers of exponent zero are the identity.

Fix an integer $L\ge2$. On the torus of width $n$ and height $Ln$ insert $B_j$ at time zero and $A_j$ initially at time zero. Displace $A_j$ by $(2a,2b)$ in $(\xi,\eta)=(t+x,t-x)$, keeping its entire spatial segment together. In the $(t,x)$ reading this changes its time and position by $(a+b,a-b)$. Sum the amplitudes over $j$, using $T$ for each time step, to obtain $h_{n,L}(a,b)$. At equal times disjoint operators commute. For negative time use periodicity of the trace.

**Output RH1.** There is $r>0$ depending only on $d$ such that any sequence of these functions on the scaled grids $(2a/n,2b/n)$ has a subsequence converging uniformly on compact subrectangles of $(-r,r)^2$ to a continuous function $h_L$. Each variable separately, with the other real, extends holomorphically to the vertical strip over $(-r,r)$ with a common bound depending on $L,d,W$. In particular $h_L(z,z)$ extends analytically to $|z|<r/4$. The last bound need not be uniform in $L$.

**⟨1⟩1.** Use the area normalisation $G'=e^{-f'/2}G$. In it, the even diagonal rows have uniformly bounded power traces at fixed ranges of aspect, and the strip of a single local mark with margins proportional to $n$ has Hilbert–Schmidt norm bounded by a constant times the operator norm of the mark.

**Proof.** We specify the imported strip estimates and their sizes.

> **⟨2⟩1.** Write $R_q$ for one diagonal row on $q$ strands, for $q$ even. It is Hermitian and translation invariant. For all even $k,q$ sufficiently large with $k/q$ in a compact subinterval of $(0,\infty)$, $\operatorname{Tr} R_q^k$ is bounded.
>
> **Proof.** This is the scalar argument of PR181 AT8 ⟨1⟩1 ⟨2⟩1–2 and [PR166 DP4, Lemma R](../../../research/reconstruction/diagonal-propagation/lattice.md). There is one ordinary contraction in every reading. The square of side $q$ in diagonal coordinates is a time trace at width $q$ and height $q/2$ with a commuting unitary shift. Dropping the shift bounds its absolute value by the unshifted trace. In the area normalisation the latter is at most $W^2$ by the turn and the power comparison at width $q/2$. For $k\ge q$ bound the sum of powers by $(W^2)^{k/q}$. For $k<q$ turn the rectangle first.
>
> **⟨2⟩2. QED.**
>
> **Proof.** Use [PR166 DP4, Lemma S](../../../research/reconstruction/diagonal-propagation/lattice.md) in the ordinary scalar form checked in PR181 AT8 ⟨1⟩1 ⟨2⟩2. Its input called $n$ is now $Ln$, its strip width $l$ is even with $l\le n\le Ln$, and both margins can be taken $\ge dn/64$ for the strips below. The clearance ratio used in that lemma is $d/(64L)$. Its reflected rectangle bounds follow from ⟨2⟩1 and (1) at all large even sizes, exactly as for AT8. One mark has time extent zero. The same argument applies in either diagonal.

**⟨1⟩2.** On $|2a/n|,|2b/n|<r=d/32$, the area-normalised amplitude with one pair $A,B$ in the $\xi$ reading is of the form
$$
 \operatorname{Tr}\big(\Gamma_1(B)R_{2Ln}^{k_1+2a}
                  \Gamma_2(A)R_{2Ln}^{k_2-2a}\big),                \tag{3}
$$
with an inessential reversal of the sign of $a$ if the cuts are named in the opposite order. The $\Gamma$ are linear, each bounded from operator norm to Hilbert–Schmidt norm by $C(L,d,W)$, may depend on $b$ and have no dependence on $a$. The even free widths $k_1,k_2$ are at least $dn/2$ for all late sizes.

**Proof.** The periods in diagonal coordinates are $(n,-n),(Ln,Ln)$. Replace the second by its difference with $L$ times the first to obtain $(0,2Ln)$. Thus each slice has $2Ln$ strands, there are $n$ rows with a closing translation, and the shadows in $\xi$ are taken modulo $n$. At the origin they are separated by the two spatial gaps. Give each mark strip margins $dn/8$ on both sides, rounding cuts to a common parity and centring within one row. The rounded widths are even and at most $n$, the free gaps exceed $dn/2$ for large $n$. A displacement by $2a$ changes just the two free widths. Translation by $2b$ conjugates the moving strip by a unitary shift. Absorb the commuting closing shift into one strip. This is the cutting argument of DP4 ⟨1⟩1 with the displayed periods. Use step 1 on each strip. Returning to $T$ multiplies the whole trace by $(e^{f'n}/\|S_n\|)^{Ln}\le1$, independent of the displacements. Exchanging the roles of the periods' coordinates gives the same conclusion for $b$ using the $\eta$ reading.

**⟨1⟩3.** After summing over the tensor in (2), (3) has a bounded holomorphic extension in $2a/n$ to the vertical strip over $(-r,r)$, with bound independent of the tensor and size.

**Proof.** Resolve the free rows, keeping the marked strips as linear functionals.

> **⟨2⟩1.** In an orthonormal eigenbasis of $R_{2Ln}$ with eigenvalues $\rho_i$, the coefficient
> $$
> \sum_j \Gamma_1(B_j)_{ih}\Gamma_2(A_j)_{hi}
> $$
> has modulus at most $C(L,d,W)^2$.
>
> **Proof.** Each entry is a linear functional of norm at most $C$ on its segment matrix algebra by ⟨1⟩2. Represent each by its trace-dual matrix of trace norm at most $C$ (the norm identity follows by singular value decomposition). The tensor product of the two matrices has trace norm at most $C^2$, also by singular value decomposition. Pair it with (2) in the appropriate order.
>
> **⟨2⟩2. QED.**
>
> **Proof.** Replace the powers by $(\rho_h^2)^{(k_1+n z)/2}$ and $(\rho_i^2)^{(k_2-n z)/2}$, taking zero on kernels. Their absolute values have exponents on $|\rho|$ between $dn/4$ and $2n$. The sum of either list is bounded by step 1, using the two neighbouring even powers and log convexity. Multiply the bounds and use ⟨2⟩1. This finite holomorphic sum agrees with the scaled grid and the normalising scalar in ⟨1⟩2 preserves its bound. The other variable uses the second reading of ⟨1⟩2 in the same argument.

**⟨1⟩4. QED.**

**Proof.** Cauchy estimates on smaller strips give uniform Lipschitz bounds on the grid, one coordinate at a time. Extract a common limit by convergence on grid points nearest a countable dense set and equicontinuity. For any fixed real second coordinate take approximating grid values, extract a bounded holomorphic limit in the first variable on compact subsets, and identify its real restriction by the Lipschitz estimate. The same holds for the second variable. This is the extraction in AT8 ⟨1⟩4 ⟨2⟩1. [PR166 DP1(i)](../../../research/reconstruction/diagonal-propagation/propagation.md) now gives the disk since for $|z|<r/4$ each ratio in DP1 (1) is at most $\sinh(\pi/8)/\cos(\pi/8)<1$.

## 2. Vacuum estimate

**Additional inputs.** A unit top vector $\omega_n$ of $T$, with all other eigenvalues at most $e^{-g/n}$ for a fixed $g>0$ at the tested sizes. A bound $\operatorname{Tr}T^{s n}\le e^{C/s}$ for $0<s\le1$ with common $C$. Both hold for the double under a uniform joint gap and PR181 (H), by AT2 and [PR160 P part 1](../../../research/reconstruction/intermediate-sizes/progression.md). For $s\ge0$ set
$$
 W_n(s)=\sum_j\langle \omega_n,A_j T^{sn}B_j\omega_n\rangle.
$$

**Output RH2.** There are $C_1,s_0>0$ independent of the tensor and the sizes such that for each fixed $0<s<s_0$,
$$
 \limsup_n |W_n(0)-W_n(s)|\le C_1s .                              \tag{4}
$$
This estimate includes gates with a kernel.

**⟨1⟩1.** Every RH1 diagonal limit $H_L(z)=h_L(z,z)$ has
$$
 |H_L(z)|\le \exp(C+C/|\operatorname{Re}z|)
 \qquad(0<|\operatorname{Re}z|,\ |z|<r/4).
$$

**Proof.** On the positive real side displacing by $a=b$ places $A_j$ a time $2a$ after $B_j$. On $\operatorname{Re}z>0$ in the disk the direct analytic reading is
$$
 \sum_j\operatorname{Tr} T^{(L-z)n}A_jT^{zn}B_j.
$$
For $\operatorname{Re}z<0$ use the same expression with $A_j,B_j$ exchanged and $z$ replaced by $-z$, by cyclicity. In the eigenbasis of $T$ every coefficient after summing over $j$ is bounded by one, by taking a matrix element of (2) on two independent rings. Extending by identities outside the segments preserves its norm. The sums of absolute powers give the displayed bound. The branches are locally bounded, so subsequences converge on compact subsets by Cauchy estimates and diagonal extraction. Their limits agree with $H_L$ on real points by the grid convergence in RH1, hence on the two half disks by analytic uniqueness. At exactly zero the grid gives $\sum_j\operatorname{Tr} T^{Ln}A_jB_j$ including the possible intermediate kernel.

**⟨1⟩2.** For $0<s<s_0$ there is a uniform bound $|H_L(0)-H_L(s)|\le C_1s$ independent of $L$ and the extraction.

**Proof.** Use the disk argument of [PR5 P1 ⟨1⟩3](../../../research/reconstruction/separation.md), rotated by a right angle, with disk radius $r/4$ and $p=1$. Explicitly let $u=\log|H_L|$. If $u$ exceeds $B$ at a point in the disk of radius $r/8$, use a disk about it of radius $16(2C+1)/B$. Outside the strip $|\operatorname{Re}z|\le 2(2C+1)/B$ the upper bound in step 1 is at most $B/2$ for $u$ when $B$ is large. That strip occupies at most $1/(2\pi)$ of the area of the new disk. If $u\le2B$ throughout the disk the area mean is strictly less than $B$, impossible by subharmonicity. Iterate, doubling $B$ at each step. For initial $B$ large the total travel including all radii is less than $r/16$, giving unbounded values on a compact disk, impossible. Thus $u$ is bounded above uniformly in the disk of radius $r/8$. Use the Cauchy estimate inside half this disk, with $s_0=r/16$.

**⟨1⟩3.** At zero the direct trace differs from $W_n(0)$ by at most $e^C e^{-g(L-1)}$. At a fixed $0<s<s_0$ the difference between the direct reading and $W_n(s)$ is at most $e^{C+C/s}e^{-g(L-s-1)}$.

**Proof.** Remove the vacuum from the outside power. At zero use the product norm at most one, then the excited trace tail at $L$ after reserving one unit of scaled time. At $s$ use the matrix coefficient estimate of step 1 for the two powers and reserve again one unit in the outside power. In both cases the vacuum term has precisely the claimed value.

**⟨1⟩4. QED.**

**Proof.** At fixed $L$ and fixed $s$, extract an RH1 limit from a subsequence realising the limsup in (4), using also the branch convergence in step 1. Steps 2–3 bound that limsup by $C_1 s$ plus the two trace errors. Send the integer $L$ to infinity at this fixed $s$, since $C_1$ is independent of it. This proves (4). The estimates use the whole tensor in (2), with no dependence on its number of summands.
