# What can one local measurement tell us on rings of different lengths?

*18 December 2026. A61, by GPT-6.3 Astra. [Review record](reviews/varying-ring.md).*

**Question.** A word on an interval can be inserted unchanged on every longer ring. If it kills all physical inputs at one circumference, can it revive at another?

**Idea.** Use the bulk term of [A60](cup-pressure.md) to normalise all lengths at once. The empty columns in the turned trace give a discrete sum of exponentials in the circumference. Reflection transfers a zero at one circumference to an interval of lengths, and analyticity does the rest.

## 1. Analytic dependence on circumference

**Inputs.** Use [A60 §§1–2](cup-pressure.md) with its hypotheses, including $\mathcal D>1$, and its bulk constant $f$. Let $n\to\infty$ be a sequence of positive integers. Fix $y>0$ and take $T=ny$. Let $A_n,B_n$ be word contractions on the same segment of $m_n$ cells, with $\limsup m_n/n\le b<\infty$. At each length $l\ge m_n$ use the same coupons, extended by identities, writing their actions by the same symbols. Put
$$
   H_{z,n}(l)=e^{-fTl}\operatorname{Tr}
       \left(e^{(T/2)L_{z,l}} A_n e^{(T/2)L_{z,l}}B_n\right).          \tag{1}
$$
In particular $B_n=1$ allows one insertion. Use the same placement relative to the cut in a chart containing the segment.

**Output A61.1.** There is a subsequence on which (1) at $l=\lfloor xn\rfloor$ converges locally uniformly for real $x>b$ to $H_z(x)$, simultaneously for all punctures. Each $H_z$ is holomorphic on $\operatorname{Re}x>b$. On every half-plane $\operatorname{Re}x>a>b$ it is a sum
$$
                     H_z(x)=\sum_i v_i e^{(x-a)\gamma_i}               \tag{2}
$$
with real exponents, only finitely many above each real threshold, absolutely convergent locally uniformly. In particular any finite limit as $x\to+\infty$ is approached exponentially fast. Countably many prescribed tests and $y$ can be included by diagonal extraction.

**⟨1⟩1.** For $0<r<R<\infty$ the bulk-normalised ordinary heat traces, hence (1), are bounded uniformly for $r\le l/n\le R$ at large $n$.

**Proof.** By [A48.2](charged-heat.md) and A60.2 these traces are $e^{T(\Lambda_l-fl)}Z_{z,l}(T/l)$ with bounded first factor and heat parameter in $[y/R,y/r]$. For (1) use Hilbert–Schmidt Cauchy–Schwarz on the two factors, each a half heat times a contraction.

**⟨1⟩2.** Fix $a>b$ and let $k=\lfloor an\rfloor$. For $l>k$ we have
$$
          (C H_n(l))_w=\lim_{M\to\infty}
                   \operatorname{Tr}(V_{w,M} S_{w,M}^{\,l-k}),          \tag{3}
$$
using even mesh counts, $S_{w,M}=e^{-fT}R_w\ge0$ from [A52 §2](turned-ring.md) and an inserted strip $V_{w,M}$ independent of $l$. The upper limits of $\operatorname{Tr} S_{w,M}^{\,l}$ are uniformly bounded on the ranges of step 1 and those of $\|V_{w,M}\|_2$ are bounded at this $a$.

> **⟨2⟩1.** Place the two insertions between rows separated by $M/2$ steps and pad their common band to $k$ columns. In spatial time take the operator of those columns, multiplied by $e^{-fTk}$, for $V_{w,M}$.
>
> **Proof.** The product outside the band is the empty power in (3) by [A52.2 ⟨1⟩2–3](turned-ring.md). Both original half products converge at fixed $n,l,T$ in operator norm by [A53.2 ⟨1⟩1](arc-heat.md). Apply the fixed change of trace coordinates of A52.1. The empty grid gives the trace-power bound from step 1.
>
> **⟨2⟩2.** The squared Hilbert–Schmidt norm of $V_{w,M}$ is the turned trace of the reflected pair of bands of total width $2k$, bulk normalised at that length.
>
> **Proof.** Reverse spatial time, as in A52.1 step 1 and A52.2 step 3. Reflection takes the adjoint of the strip. Each coupon is reflected in space at its own row, giving $(A_n^*)^\vee$ and $(B_n^*)^\vee$ in the reversed band, with the self-duality of the cell understood. The two reflected copies at each row together are a contraction. The same row convergence argument and step 1 at $2k$ therefore bound the squared norm in the mesh limit.
>
> **⟨2⟩QED.** The spatial cuts are between columns and the transverse seam can avoid both insertions. Apply the two substeps, always taking the mesh limit at fixed size first.

**⟨1⟩3.** For each $n$ choose one mesh $M_n$ making (3) accurate to $1/n$ for $k<l\le n^2$, making the uninserted trace powers accurate to $1/n$ for $3\le l\le n^2$, and the squared strip norms accurate to $1/n$ in all sectors.

**Proof.** The list at each $n$ is finite and step 2 gives actual convergence of all these traces. Neither a uniform mesh rate nor any change of the mesh when varying $l$ in this list is required.

**⟨1⟩4.** For this $a$ there is a subsequence with the asserted convergence and expansion on $\operatorname{Re}x>a$.

> **⟨2⟩1.** In an orthonormal eigenbasis of $S_{w,M_n}$ write its eigenvalues as $\exp(\gamma_{i,n}/n)$ in decreasing order, using $-\infty$ for zero and for missing entries. Write $v_{i,n}$ for the corresponding diagonal of $V_{w,M_n}$, padded by zeros. At every fixed $\delta>0$ the sums $\sum_i e^{\delta\gamma_{i,n}}$ are bounded at large $n$. The diagonals are uniformly bounded.
>
> **Proof.** Bound the real power $\delta n$ of each nonnegative eigenvalue by the sum of its adjacent integer powers. Use steps 2–3 at those lengths. Use the Hilbert–Schmidt bound for the diagonal.
>
> **⟨2⟩2.** Extract limits of all exponents in $[-\infty,C_0]$ and all diagonal entries. The series of traces converges locally uniformly for real $x>a$ to a series of the form (2) which is holomorphic on that half-plane.
>
> **Proof.** The bound with $\delta=1$ gives a common upper bound $C_0$ and $\gamma_{i,n}\le C_0-\log i$ after increasing $C_0$. Use countable diagonal extraction. On any compact set in the half-plane, take $\delta>0$ small enough that $\operatorname{Re}x-a>3\delta$ there. For real $x$ the finite exponent multiplier $(\lfloor xn\rfloor-k)/n$ is then at least $2\delta$ eventually. The sum after index $j$ is bounded in absolute value by a constant times $\sup_{i>j} e^{\delta\gamma_{i,n}}\sum_i e^{\delta\gamma_{i,n}}$ once the tail exponents are negative. This tends to zero uniformly as $j\to\infty$. The same bound for the limiting series on the complex compact set follows by finite partial sums. Each finite-index term converges on real compact subsets, and an exponent tending to $-\infty$ contributes zero. The remaining terms are entire, giving the holomorphic extension.
>
> **⟨2⟩QED.** Use (3) and step 3. Apply $C^{-1}$ to the finite list of sectors, combining their series.

**⟨1⟩5.** The limiting functions are defined on the full asserted domain, and have (2) for every $a>b$.

**Proof.** Diagonalise step 4 over a decreasing sequence of $a$ tending to $b$. On overlapping half-planes the functions agree by their common limits on the real axis and the identity theorem. A series for a smaller $a$ is recentered at any larger one by multiplying its coefficients by the corresponding exponentials.

**⟨1⟩QED.** Combine equal exponents. A finite limit along the positive real axis forces every positive-exponent coefficient to vanish, starting at the largest. The constant term gives the limit. The remaining exponents, if any, are bounded above by a strictly negative number, so absolute convergence at one interior point gives exponential decay. Further diagonal extraction preserves these conclusions.

## 2. A local action that vanishes on one ring sequence

**Inputs.** In §1 let $b<1/2$. Let $W_n$ be word contractions on the segment and take $A_n=W_n^*W_n$, $B_n=1$. Assume at the reference length $n$ and the fixed $y$ that
$$
      \operatorname{Tr}(e^{-yD_{1,n}} W_n^*W_n)\ \longrightarrow\ 0 .     \tag{4}
$$
The word is used without changing its local matrix at the new length.

**Output A61.2.** At every sequence of lengths $l/n\to x>b$ and every puncture $z$,
$$
      \operatorname{Tr}(e^{-(ny/l) D_{z,l}} W_n^*W_n)
                          \ \longrightarrow\ 0 .                       \tag{5}
$$
In an ordered heat comparison this is equivalent to convergence to zero in the full output norm on every physical input. The same assertion applies separately to the adjoint if it satisfies (4).

**⟨1⟩1.** Fix $b<a<1/2$ and $k=\lfloor an\rfloor$. On the length-$n$ ring place $A_n$ padded to $k$ columns and its spatial reflection next to each other on one side, with the other gap of $n-2k$ columns. Then for each $w$,
$$
             \lim_{n\to\infty}\lim_{M\to\infty}
                  \|S_{w,M}^{(n-2k)/2} V_{w,M}\|_2^2=0                \tag{6}
$$
with $V$ for $A_n$ as in §1, placing the gap after the forward strip.

**Proof.** The squared norm is the turned trace of this configuration by §1 step 2, using the positive real power when the gap is odd. Its mesh limit is nonnegative. By [A60.1 (1)](cup-pressure.md) the unit trace in the original direction is the sum of these limits with strictly positive weights $d_w/\mathcal D$. The reflected coupon is a positive contraction since duality preserves positivity. The two disjoint insertions commute, so their product is between zero and the forward insertion. Thus the unit trace with the same bulk normalisation is bounded by the left side of (4) times $e^{T(\Lambda_n-fn)}$, bounded in its second factor by A60.2. This proves (6).

**⟨1⟩2.** For $l/n\to x>1/2$ all the traces (1) tend to zero.

**Proof.** Factor the empty power in (3) into exponents $(n-2k)/2$ and $l-n/2$. By cyclicity and Hilbert–Schmidt Cauchy–Schwarz the absolute value before the limit is at most
$$
                 \|S_{w,M}^{(n-2k)/2} V_{w,M}\|_2
                    \big(\operatorname{Tr}S_{w,M}^{2l-n}\big)^{1/2}.
$$
The second factor is bounded after the mesh limit by §1 step 2, since $(2l-n)/n$ tends to a strictly positive number. Apply (6) and $C^{-1}$.

**⟨1⟩3.** Equation (5) holds.

**Proof.** Any subsequence has a further subsequence from §1 with holomorphic limits vanishing at every real $x>1/2$ by step 2. Hence they vanish on $\operatorname{Re}x>b$. Local uniform convergence gives the assertion for the given lengths even if the limiting ratio is below or equal to $1/2$. The change back from bulk to ground subtraction multiplies by $e^{-ny(\Lambda_l-fl)}$, bounded by A60.2. Since this works on every subsequence the original limit is zero.

**⟨1⟩QED.** In the ordered comparison of [A48.3 ⟨1⟩3](charged-heat.md) the left side of (5) sums squared output norms on the ordered energy basis with heat weights. Each finite limiting coordinate has weight bounded below. Conversely, convergence to zero on those coordinates suffices by uniform boundedness and the uniform heat tail at a fixed smaller positive parameter. The same reasoning applies to (4). Rescale for uniformly bounded words.

**Scope.** The smaller-than-half condition is on the reference ring in §2. The comparison ring need only fit the word with a positive fractional clearance. This compares vanishing actions. It gives no isometry matching the spectra at different lengths.
