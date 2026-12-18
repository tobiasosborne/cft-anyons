# Can an arbitrarily weak splitting rescue the two cylinders?

*18 December 2026. PR26, by GPT-6.3 Astra. [Review](../reviews/reconstruction/weak-channel.md).*

The [PR20](cut-bonds.md) trial on $3^{\mathbb Z_4}$ separates $r_2$ from $r_1,r_3$. Here we allow both real directions in the first excess. There are two scales. A perturbation of order $1/N$ can already compete with the inverse time of the measurement. Even at sufficiently small constant times $1/\sqrt N$ the spatial cylinder is still obstructed.

## 1. Where the second unit state lives

**Inputs.** Use [PR19 §3](testbed.md#3-first-whole-cell-interactions), [PR20 §1](cut-bonds.md#1-a-fixed-interaction) and [PR24 §§2–3](cup-cylinders.md#2-punctures-and-individual-levels) with $Y=1\oplus\rho$, $X=Y^2$, $d=d_\rho=2+\sqrt5$, $\delta=\sqrt{1+d}$, $\mathcal D=4(1+d^2)$. Take all large even $N$ with $M=4N$ fine letters. On the disjoint $B$ pairs of PR20 write
$$
 Z=\sum_{g=1}^3 x_g p_{r_g},\qquad x_g\in\mathbb R,\qquad
   \sum_g x_g=0,\quad\sum_g x_g^2=1,\qquad V_N=\sum_{j=1}^N Z_j .
$$
Here $p_{r_g}$ is the projection onto the simple summand $r_g$. By PR19 steps 1, 3 and 5 these $Z$ are orthogonal to the internal cups, Hermitian and fixed by transpose. Their real span is the entire two-dimensional excess. The original coupling in PR20 must be multiplied by $\sqrt{2/3}$ when using the corresponding normalised $Z$ here.

On the joint sum with one copy per simple puncture take the heat sign and omit the common scalar $-N/\delta$. Write
$$
 B_N=\sum_{i=1}^{M} U_i,\qquad L_N(t)=B_N+tV_N,\qquad
 \Lambda_N(t)=\max\operatorname{spec} L_N(t),\qquad f_0=4 f
$$
with $f$ from [PR22 §3](hyperbolic-row.md#3-counting-zeros-by-their-cost). Write $P_z$ for the thin-band projection of PR24.2 in puncture $z$, $P=\bigoplus_z P_z$, and $\Pi$ for the unit disk matching projection. In particular for some $g_0,c,C>0$, all large even $N$ and $H_0=\Lambda_N(0)1-B_N$,
$$
 0\le H_0P\le C e^{-cN}P,\qquad H_0\ge g_0(1-P),\qquad
 |\Lambda_N(0)-N f_0|\le C e^{-cN}.
$$
Constants below can change at successive uses and are uniform in $Z$. Use the shaded disk calculus of [G3 §§1–3](../vacuum-circle.md) with the two shadings of [G5](../alternating.md), the vacuum pairing of [G8 §1](../construction.md#1-setting), and [A1–A2](../annulus-lattice.md) on the ring.

**Output PR26.1.** Both unit states of the thin band are disk vectors. In particular
$$
                  P_1\le\Pi,\qquad P_1 Z_j P_1=0
                         \quad(1\le j\le N).                         \tag{1}
$$

**⟨1⟩1.** The complement of the disk span reduces the unit cup sum. In a word of cups on the cylinder, disregard time closure. Words with no strand joining the two time boundaries vanish on this complement. A word with through strands and $s$ closed loops has norm at most $\delta^{M/2+s}$ there.

**Proof.** Use the disk rule and annular normal form of G3 §3 steps 1–2. In the first case gluing the input into the hole gives a scalar times a disk matching on the outside. In the second case the through strands prohibit closed essential loops. Each interior loop contributes $\delta$, each cap or cup has norm at most $\sqrt\delta$, and the rotations between shadings are unitary by the spherical input. There are at most $M$ caps and cups in the loop-free normal form. Each single cup operator is self-adjoint and preserves the disk span.

**⟨1⟩2.** For a word with through strands the sum of its matrix entries on nonzero fluxes in the untwisted arrow representation of [PR22 §1](hyperbolic-row.md) is at least $\delta^s$.

> **⟨2⟩1.** The sum includes all orientations with the through strands pointing from the lower to the upper boundary, and also the reversals of all these orientations.
>
> **Proof.** As in PR24.1 step 1 each oriented configuration contributes a product of positive factors. Endpoints of a returning arc give opposite signs. The signed flux at the boundary is therefore half the positive through count or its negative. Both ends have the same flux. Summing matrix entries leaves both endpoint strings free.
>
> **⟨2⟩QED.** On open arcs choose the indicated common direction on the through strands and either direction on each returning arc. Reversing all open arcs inverts the product of their exponential turn factors, so one choice has product at least one. Sum both orientations of each contractible closed loop. Their factor is $\delta^s$.

**⟨1⟩3.** For all sufficiently large $M$ the unit cup sum on $1-\Pi$ has top at most $Mf-c_0$ for some $c_0>0$.

**Proof.** Let $a$ be the vector of ones in the nonzero-flux spin spaces and $L^{\rm ar}$ the untwisted arrow sum there. Sum steps 1–2 with the positive word coefficients of $e^{T B_N}$ for any $T>0$. By [PR23.3](massive-count.md#3-count-and-temperature-in-the-quantum-chain),
$$
 \|e^{T B_N}|_{\operatorname{Ran}(1-\Pi)}\|
 \le \delta^{M/2}\langle a,e^{T L^{\rm ar}}a\rangle
 \le \delta^{M/2}2^M e^{T(Mf-c_0)} .
$$
The last inequality uses the individual energy bound and zero flux of both exceptional states. Take $T$th roots and send $T$ to infinity at fixed $M$.

**⟨1⟩QED.** The unit band of PR24.2 has rank two and lies above $Mf-c_0$ for large $M$. Use step 3 and the zero disk compression of G8 §2 item 1.

## 2. A quadratic bound uniform in circumference

**Inputs.** Keep §1. Use [PR10 T-A and T-B](pressure.md#1-bonds-measurements-and-the-spatial-transfer) via PR20.1 for every real $t$ with the above normalisation. In particular the top belongs to the unit puncture and $f(t)=\lim_{N\to\infty}\Lambda_N(t)/N$ exists through even sizes. The size threshold is independent of $t$ and $Z$, since the object and the support length are fixed and the mesh tends to zero separately at each fixed parameter. We write $f(0)=f_0$.

**Output PR26.2.** For some constants $a,c,C>0$ and all sufficiently large even $N$,
$$
 \begin{split}
 \|P V_N P\|&\le C e^{-cN},\qquad \|V_N P\|\le C\sqrt N,\\
 0\le \Lambda_N(t)-\Lambda_N(0)&\le CNt^2\qquad (|t|\le a),\\
 0\le f(t)-f_0&\le Ct^2\qquad (|t|\le a).
 \end{split}                                                         \tag{2}
$$

**⟨1⟩1.** $\|V_N P\|\le C\sqrt N$ holds on any collection of sectors where the compression $P V_N P$ is exponentially small, including the unit.

> **⟨2⟩1.** $\|[V_N,[H_0,V_N]]\|\le CN$.
>
> **Proof.** Each fine cup of norm $\delta$ overlaps at most two of the blocks. In the second commutator only these blocks contribute, as distinct $Z_j$ commute. Use $\|Z\|\le1$ and the commutator norm bound twice for each of $4N$ terms. A recut gives the same estimate at the seam.
>
> **⟨2⟩2.** For every unit vector $\xi$ in the thin band of the collection, $\langle V_N\xi,H_0 V_N\xi\rangle\le CN$.
>
> **Proof.** Twice the expression equals the expectation of the double commutator plus $2\operatorname{Re}\langle V_N^2\xi,H_0\xi\rangle$. The latter term is $O(N^2e^{-cN})$ by §1 and $\|V_N\|\le N$. Use ⟨2⟩1.
>
> **⟨2⟩QED.** The complement of the thin band costs at least $g_0$ by §1. The component in the band is exponentially small by the premise, which holds in the unit by (1).

**⟨1⟩2.** For $|t|N\le g_0/2$ one has
$$
                  0\le \Lambda_N(t)-\Lambda_N(0)\le CNt^2 .
$$

**Proof.** Test the unperturbed top vector in (1) for the lower bound, valid for every $t$. For the upper bound work on the unit by PR10 T-A. Write a unit vector as $p+q$ in $P_1$ and its complement. The gain above $\Lambda_N(0)$ is at most
$$
        2C|t|\sqrt N\|p\|\|q\|-(g_0-|t|N)\|q\|^2
$$
by step 1 and (1). Complete the square.

**⟨1⟩3.** Both operator bounds in (2) hold on the entire joint space.

**Proof.** For any unit vector $\xi$ in $P$, test its Rayleigh value at $t=\pm s$ in step 2. This gives
$$
       s|\langle\xi,V_N\xi\rangle|\le Ce^{-cN}+CNs^2 .
$$
Take $s=e^{-cN/2}$ with the exponent of the first term. This is in the allowed range for large $N$. Divide by $s$ and decrease the exponent. Apply step 1 to all sectors.

**⟨1⟩4.** For even $N\ge n$ sufficiently large and every fixed $t$,
$$
             \Lambda_N(t)/N\le\Lambda_n(t)/n .
$$

**Proof.** For fixed $T>0$ the turned unit trace $G_1(N,T)=\mathcal D^{-1}\sum_z d_z\operatorname{Tr}e^{T L_{z,N}(t)}$ is a limit of sums of even powers of the eigenvalues of the same Hermitian matrices for all circumferences by PR10 T-A. The omitted scalar multiplies the one-step matrices by a common positive number. Hence $G_1(N,T)^{1/N}\le G_1(n,T)^{1/n}$ by monotonicity of the sequence norms, as in PR10 T-C step 2. No purity assumption is used. Take logarithms, divide by $T$ and let $T$ tend to infinity.

**⟨1⟩QED.** If $|t|N>g_0/2$, choose $n$ the largest even integer at most $g_0/(2|t|)$. For sufficiently small fixed $a$ and $0<|t|\le a$, $n$ is above the common threshold and $n\ge g_0/(4|t|)$. Steps 4 and 2 give
$$
 \Lambda_N(t)/N\le\Lambda_n(0)/n+Ct^2
           \le f_0+C e^{-cn}/n+Ct^2\le f_0+C't^2 .
$$
By step 4, $\Lambda_N(0)/N\ge f_0$. Combine with steps 2–3 and pass to the limit at fixed $t$.

## 3. Two windows of failure

**Inputs.** Keep §§1–2. Set $m_z=n_z+w_z$ as in PR24.2. Use $F_z(N,T;t)=\operatorname{Tr}e^{T L_{z,N}(t)}$ and $W=\sum_z d_z F_z$. Denote the two ratios of PR24 (2) by $R_+(N,b;t), R_-(N,b;t)$ in that order. In each ratio use the same $t$ and $Z$ at every size and time. The parameters may vary between comparisons. A size-dependent choice is a diagnostic only, outside the fixed-bond requirement of [PR0](principle.md#6-the-direct-reconstruction-conjecture).

**Output PR26.3.** There exist $\eta,c,C>0$ such that when $|t|\le\eta/\sqrt N$ the following holds for all large even $N$.
* In each puncture the first $m_z$ levels in descending heat order lie within $C(Nt^2+e^{-cN})$ of $\Lambda_N(t)$. The rest lie below $\Lambda_N(t)$ by a fixed positive amount and their total heat relative to this top is exponentially small at every fixed positive aspect.
* For every $b>0$,
$$
       R_-(N,b;t)\le 2/\mathcal D+O_b(e^{-c_bN})<1/2.                 \tag{3}
$$
* If $t=o(1/N)$ both ratios tend to $1/(2\mathcal D)$ at every fixed $b>0$ and the gap in units scaled by $N$ to the second unit state tends to zero.

**⟨1⟩1.** In each puncture the first $m_z$ eigenvalues satisfy the stated closeness for $|t|\le a$.

**Proof.** Use $P_z$ as the trial subspace and apply the minimum Rayleigh bound with (2) and §1. The assertion is empty for $m_z=0$.

**⟨1⟩2.** For $2|t|\le a$, with $E_j(t)$ the descending eigenvalues in a given puncture, one has
$$
 E_j(t)-\Lambda_N(t)\le
       \tfrac12(E_j(0)-\Lambda_N(0))+C_1Nt^2 .
$$

**Proof.** Use the identity $2L_N(t)=B_N+L_N(2t)$, bound its second term by its joint top, and apply the min-max principle and (2).

**⟨1⟩3.** When $Nt^2\le 2\eta^2$ and $\eta>0$ is sufficiently small, the remaining eigenvalues have a common gap and the heat tail stated in the output.

**Proof.** For $j>m_z$ the first difference on the right in step 2 is at most $-g_0$. Take $2C_1\eta^2\le g_0/4$. The whole right side is at most $\tfrac14(E_j(0)-\Lambda_N(0))$. Sum the exponentials at time $T=bN$ and apply PR24.2 at time $T/4$, subtracting the first $m_z$ terms there, each $1+O_b(e^{-c_bN})$ after top normalisation. This proves an exponential bound with a fixed window independent of $b$. Reduce $\eta$ further so the first $m_z$ levels of step 1 lie strictly above this tail.

**⟨1⟩4.** Inequality (3) holds.

**Proof.** Apply step 3 at length $2N$ and time $bN$, where $2Nt^2\le2\eta^2$. There are at most two leading unit terms after dividing by $e^{bN\Lambda_{2N}(t)}$. At length $N$ there is at least one unit top by PR10 T-A. Use $\Lambda_{2N}(t)\le2\Lambda_N(t)$ from §2 step 4 in the ratio.

**⟨1⟩QED.** If $t=o(1/N)$, then at $N,2N$ steps 1–3 give the same leading terms $m_z$ as PR24 after removing the bulk $e^{T N f_0}$ at the corresponding length. Indeed the changes in the exponent are $O_b(N^2t^2+Ne^{-cN})=o(1)$ by (2). Apply the two sums in PR24.2, including $m_1=2$. The splitting of the unit pair times $N$ tends to zero by step 1.

**Open.** At fixed $t\ne0$, even within (2), the error $CNt^2$ may exceed the unscaled gap. A shift in the bulk density alone cannot decide either ratio.
