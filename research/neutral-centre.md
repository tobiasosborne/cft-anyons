# How many neutral components could the vacuum miss?

*18 December 2026. A67, by GPT-6.3 Astra. [Review record](reviews/neutral-centre.md).*

**Question.** Could the unit-puncture heat space contain many disjoint representations of the neutral operations? How low would their first energies have to be?

**Idea.** A projection in the global commutant is available in an arbitrarily short arc. Reflect a band carrying it into a ring of much smaller circumference. The cost of the original energy in the resulting bound becomes arbitrarily small. Each orthogonal component then consumes a place in the same bounded energy window.

## 1. The commutant and the eigenvectors

**Inputs.** Take [A48 §§2–3](charged-heat.md) with its uniform cups and buffered crossings, $\mathcal D>1$ and any joint local extraction. In the unit puncture use the Hilbert space $H_1$, scaled energy $D$, proper arc algebras $M(I)$, global algebra $\mathcal M$ and vacuum $\Omega$ of [A66](arc-cyclicity.md). Write $Q_E$ for the spectral projection of $D$ at $E$.

**Output A67.1.** The global commutant $\mathcal M'$ equals the centre of $\mathcal M$ and commutes with $D$. For any nonzero energy eigenvector $\xi$ the projection onto $\overline{\mathcal M\xi}$ lies in that centre. Every proper arc generates the same space from $\xi$, which is separating for the arc algebra restricted to that space.

**⟨1⟩1.** Each self-adjoint $X\in\mathcal M'$ preserves every eigenspace of $D$.

> **⟨2⟩1.** $[X,e^{itD}Xe^{-itD}]=0$ for all sufficiently small $|t|$.
>
> **Proof.** By A66.1, $X$ belongs to every proper arc algebra. Use a short arc and a slightly larger one for [L83.3 (6)](local-time-limit.md). The translate lies in $\mathcal M$ for the asserted times.
>
> **⟨2⟩2.** Suppose all eigenspaces of energy below $E$ reduce $X$. For each unit vector $\xi$ of energy $E$ and all sufficiently small $s>0$,
> $$
>            \sum_{F>E}\|Q_F X\xi\|^2
>                      \frac{1-\cos((F-E)s)}{F-E}=0 .
> $$
>
> **Proof.** Take the expectation in $\xi$ in ⟨2⟩1, divide by $2i$ and integrate from zero to $s$. The sine series before integration is absolutely uniformly convergent since the squared norms sum to $\|X\xi\|^2$. The lower energies give zero by the supposition.
>
> **⟨2⟩QED.** Each term is nonnegative, and for each $F>E$ some such $s$ gives a positive trigonometric factor. Thus $X\xi$ has energy $E$ or vanishes. Self-adjointness gives reduction. Induct from the lowest energy using the discrete spectrum of A48.3.

**⟨1⟩2.** The commutant has the asserted properties.

**Proof.** Use real and imaginary parts in step 1. By A66.1, $\mathcal M'\subseteq\mathcal M$.

**⟨1⟩3.** For $\xi$ of energy $E$ the projection $P_I$ onto $\overline{M(I)\xi}$ commutes with $D$.

**Proof.** For $K\Subset I$, $A\in M(K)$ and all sufficiently small $|t|$, $e^{itD}A\xi=e^{itE}\tau_t(A)\xi$ lies in this closed space by L83.3 (6). Test against its orthogonal complement. Positive-energy continuation as in [A63.1 ⟨1⟩2](vacuum-motion.md) gives the inclusion for all real times. Use inner continuity as in A66.3 step 1 and both signs of time.

**⟨1⟩QED.** $P_I$ commutes with $M(I)$ by reduction, so A66.1 places it in a proper arc. Step 3 and A66.2 make it globally central. Since it fixes $\xi$ its range contains $\mathcal M\xi$ and the reverse inclusion of closed spaces is immediate. Locality and cyclicity for a disjoint arc give separation on this range. Use step 2 for the commutant.

## 2. A level near the bulk for every component

**Inputs.** Keep §1. Use the positive cup sum $L_{1,l}$ on $l$ cells, $\Lambda_l=\max\operatorname{spec} L_{1,l}$, $D_{1,l}=l(\Lambda_l-L_{1,l})$, and $f,C_*$ from [A60 §2](cup-pressure.md). Write $\lambda_j(L_{1,l})$ in decreasing order with multiplicities. Take any finite list of nonzero mutually orthogonal projections $P_i\in\mathcal M'$, $1\le i\le r$, and put $E_i=\min\operatorname{spec}(D|_{P_iH_1})$. Let $n$ run along the given extraction.

**Output A67.2.** For each fixed $0<x<1$ and $l=2\lfloor xn/2\rfloor$,
$$
       \limsup_n l\big(fl-\lambda_r(L_{1,l})\big)
                       \le x\big(C_*+2\max_i E_i\big).                 \tag{1}
$$
The centre has uniformly bounded finite dimension. In particular
$$
       \liminf_{l\to\infty} l\big(fl-\lambda_2(L_{1,l})\big)>0
               \quad\Longrightarrow\quad H_\Omega=H_1                 \tag{2}
$$
on every such extraction. The left side of (2) is an additional spectral test.

**⟨1⟩1.** At fixed $T>0$ write $F_j(A)=e^{-Tf j}\operatorname{Tr}(e^{T L_{1,j}} A)$ using the word action with identities on the remaining cells. For any positive contractive coupon $A$ on $k$ cells, $2\le k\le n-2$,
$$
                       F_n(A)^2\le F_{2k}(A) F_{2n-2k}(1).             \tag{3}
$$

> **⟨2⟩1.** Before the mesh limit the estimate for the unnormalised unit traces holds in absolute square with $A\otimes A^{\rm r}$ on the first doubled band.
>
> **Proof.** Apply [A52.2 (2)](turned-ring.md) with $a=k$, $b=n-k$. Use the positive weights $d_w/\mathcal D$ of A60.1 in the triangle inequality and Cauchy–Schwarz on the list of turned traces. The weighted sums of the two nonnegative factors are the two original unit traces by the same row formula.
>
> **⟨2⟩QED.** Pass to the mesh limit at fixed $n,k,T$ by [A53.2 ⟨1⟩1](arc-heat.md). The reflected adjoint dual preserves positive contractions, so $A\otimes A^{\rm r}\le A\otimes1$. Apply positivity of the original heat functional and cancel the bulk factors.

**⟨1⟩2.** From every subsequence take a further joint comparison extraction at $n,l,2n-l$ with the A60.2 limits $a(1),a(x),a(2-x)$ of $n(\Lambda_j-f j)$ for these three lengths $j$. Denote the two new unit energies by $D',D''$. There are orthogonal stationary projections $P'_i$ at $l$, possibly zero at this step, such that for every positive integer $y$,
$$
 \left[e^{ya(1)}\operatorname{Tr}(e^{-yD}P_i)\right]^2
 \le e^{ya(x)}\operatorname{Tr}(e^{-(y/x)D'}P'_i)
     e^{ya(2-x)}\operatorname{Tr}(e^{-(y/(2-x))D''}).                   \tag{4}
$$

> **⟨2⟩1.** The same positive contractive words implement $P_i$ and $P'_i$.
>
> **Proof.** A66.1 places each $P_i$ in a centred arc compactly inside a chart of length $b<x/2$. Take positive contractive representatives inside the chart by [A59.1 ⟨1⟩1](arc-response.md) on $2P_i-1$ and the affine map back to $[0,1]$. Use A48.3 for joint extractions and [A62 §§1–2](local-resizing.md) on the chart. The common homomorphism gives the images, retaining orthogonality. Local time comparison with positive clearance and §1 give stationarity for a neighbourhood of zero, hence for all times.
>
> **⟨2⟩QED.** Pad each word with identities to $k=l/2$ cells. The unit heat traces allow the same centring on either ring by translation. Apply (3) at $T=ny$. For each length $j$ the scalar factor is $e^{ny(\Lambda_j-f j)}$ and the heat parameter is $ny/j$. Pass to the limit at fixed $y$ using the common implementation, A48.3 trace tails and A60.2, whose local uniform limit allows these roundings.

**⟨1⟩3.** Each $P'_i$ is nonzero and its lowest energy $E'_i$ satisfies
$$
                     E'_i-x a(x)\le x(C_*+2E_i).
$$

**Proof.** The left side of (4) is positive. Take logarithms, divide by $y$ and send the integer $y$ to infinity. On each reducing range the lowest term gives the exponent, since the trace at $y=1$ is finite. Thus $2(a(1)-E_i)\le a(x)-E'_i/x+a(2-x)$. Use $a(1)>0$ and $a(2-x)\le C_*$.

**⟨1⟩4.** Equation (1) holds and the length $r$ of the list is bounded independently of it and of the extraction.

**Proof.** There are at least $r$ orthogonal states of $D'$ through $\max_i E'_i$. Ordered spectral convergence and $l(\Lambda_l-f l)\to x a(x)$ give the bound in (1) on the further extraction. Starting with any violating subsequence would contradict this bound. For the count choose $x$ after the list so $x(C_*+2\max_i E_i)<1$. All these states then lie through $C_*+1$ by A60.2. Hence $r\le e^{C_*+1}\operatorname{Tr}e^{-D'}$, uniformly bounded by A48.2–3.

**⟨1⟩QED.** In an abelian von Neumann algebra the bound in step 4 gives a finite decomposition of the identity into minimal projections by splitting any nonminimal piece. Spectral projections make the algebra scalar on each piece. By §1 this applies to the commutant. If $H_\Omega$ is proper, take its projection from A66.3 and the complement. Arbitrarily small fixed $x$ in (1) contradict the strict lower bound in (2).

**Scope.** Each minimal piece carries an irreducible global representation by the bicommutant theorem. A48 gives a gap above the actual ground. The comparison in (2) subtracts the displacement of that ground below the bulk. The available constants do not order these two contributions.
