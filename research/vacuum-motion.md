# Can an arbitrarily short arc excite the vacuum?

*18 December 2026. A63, by GPT-6.3 Astra. [Review record](reviews/vacuum-motion.md).*

**Question.** The thermal response of [A59](arc-response.md) might come entirely from initially excited states. Does the response already occur in the ground state of the uniform negative cups?

**Idea.** If the ground vector saw an arc algebra as numbers, take the projection onto all vectors seeing those same numbers. Move the same word to a shorter ring, where the arc covers more than half the ring. A state and an orthogonal copy cannot be indistinguishable on both halves. The projection then contributes at most one energy. Analyticity in circumference propagates that restriction back to the original ring. It contradicts the strictly positive inverse-length term of [A60](cup-pressure.md).

## 1. A projection fixed by time and position

**Inputs.** Use [A48 §§2–3](charged-heat.md) with its uniform cup and buffered crossing hypotheses, $\mathcal D>1$ and any of the joint ordered heat and local extractions. Use its unit space $H_1$, simple ground $\Omega$ at zero, energy $D$, neutral unit net $M$ and speed bound $v$ as in [A59 §1](arc-response.md). Write $\tau_t$ for physical time and $\alpha_s$ for the [A58 §2](spatial-lift.md) action. Assume temporarily that $M(K)\Omega=\mathbb C\Omega$ for an open arc $K$ of length $0<k<1/10$ centred at zero. Put $\chi(A)=\langle\Omega,A\Omega\rangle$ on $M(K)$. For an inner arc $J$ or $J=K$ put
$$
     P_J H_1=\{\xi:A\xi=\chi(A)\xi\text{ for every }A\in M(J)\}
$$
with $P_J$ the orthogonal projection. Write $P=P_K$.

**Output A63.1.** $P$ belongs to $M(K)$, fixes $\Omega$, and is invariant under time and the spatial action. If $P_n$ are bounded representatives implementing it on physical inputs, any sequence of lattice translates of $P_n$ also implements $P$ on the unit space.

**⟨1⟩1.** Each $P_J$ belongs to $M(J)$ and is the projection onto $\overline{M(J)'\Omega}$.

**Proof.** The defining eigenspace is an intersection of kernels of elements $A-\chi(A)1$ of $M(J)$. The kernel projections, hence their meet, lie in $M(J)$. The space contains $M(J)'\Omega$. Conversely the projection onto its indicated closure belongs to $M(J)$ by the bicommutant property and fixes $\Omega$. It therefore acts as the identity on the defining eigenspace.

**⟨1⟩2.** $P$ commutes with time.

> **⟨2⟩1.** For $J\Subset K$, $e^{itD}P H_1\subseteq P_J H_1$ for every real $t$.
>
> **Proof.** For small $|t|$, [L83.3 (6)](local-time-limit.md) sends $M(J)$ into $M(K)$ at time $-t$, so $\tau_t(M(K)')\subseteq M(J)'$. Use step 1 and invariance of $\Omega$. For $\xi\in P H_1$ and $\eta\perp P_J H_1$ the function $\langle\eta,e^{itD}\xi\rangle$ is continuous up to the real axis and holomorphic in the upper half-plane by the nonnegative spectrum. It vanishes on an interval and hence identically. Indeed reflection across that interval by complex conjugation gives a holomorphic continuation, by cancelling the boundary integrals in Morera's theorem. Use the identity theorem and boundary continuity.
>
> **⟨2⟩QED.** The intersection of these $P_J H_1$ equals $P H_1$ by inner continuity in L83.3. The equations defining that intersection extend from the directed inner star algebra to $M(K)$ by weak continuity of the vector functionals. Use both signs of $t$.

**⟨1⟩3.** $\alpha_s(P)=P$ for all $s$.

**Proof.** Apply [A59.1 ⟨1⟩2](arc-response.md) using step 2 and the length bound.

**⟨1⟩4.** For any sequence of shifts by $j_n$ cells every subsequence has a further one implementing a unitary $U$ on $H_1$ with $UPU^*=P$.

**Proof.** Pass to $j_n/n\to s$ modulo one. On each complete limiting energy block use compactness of the finite-dimensional unitaries as in [A58.2 ⟨1⟩1–2](spatial-lift.md), extracting jointly on all sectors. This gives convergence with adjoints on physical inputs by density. The unit component $U$ preserves the ground line. As in A58.2 step 3 its conjugation carries $M(K)$ onto $M(K+s)$, using also the inverse shifts. It thus sends $P$ to the projection defined by the ground character of that translated algebra. The spatial action $\alpha_s$ gives the same projection, since it too preserves the ground line. Use step 3.

**⟨1⟩QED.** On each further subsequence in step 4, convergence of products with adjoints in [L78.3–4](local-reconstruction.md) gives the asserted implementation. The limit is always $P$, so the full sequence converges.

## 2. Shortening the circumference

**Inputs.** Keep §1. Put $b=11k/10$ and let $I$ be the centred arc of length $b$. Choose positive contractions $P_n$ in the word algebra of the concentric arc of length $21k/20$ implementing $P$. They exist by [A59.1 ⟨1⟩1](arc-response.md) applied to $2P-1$, followed by $u\mapsto(1+u)/2$. For
$$
                     7k/5<x<8k/5,\qquad l=\lfloor xn\rfloor
$$
take a joint extraction at length $l$ and the further subsequence and map $\Phi$ of [A62 §§1–2](local-resizing.md) from $I$ to $I/x$ with target the unit puncture. Write $M',D'$ for that target net and energy. Use $P_n$ unchanged on the common segment.

**Output A63.2.** $P'=\Phi(P)$ is a projection commuting with $D'$ and has rank at most one, allowing rank zero.

**⟨1⟩1.** $P'$ is a projection implemented on the target by the same words, commutes with time, and satisfies
$$
                      M'(K/x) P'\subseteq\mathbb C P'.                 \tag{1}
$$

**Proof.** A62.1 gives the projection and implementation. A62.2 carries small translates in time to translates by the time divided by $x$ since $K\Subset I$. Use §1 step 2 and iterate. For (1) apply the homomorphism to $AP=\chi(A)P$ for all $A\in M(K)$ and use surjectivity in A62.2 on $K$.

**⟨1⟩2.** The target spatial action fixes $P'$.

**Proof.** For all sufficiently small $|s|$, take shifts from A58.2 on the target with $j_l/l\to s$. Then $|j_l|/n$ is eventually less than $k/50$, by choosing $|s|$ small enough. The representatives shifted by these integers still fit inside the common segment of length $\lfloor bn\rfloor$ since the margin on each side is $k/40$ in source units. On the source they implement $P$ by A63.1. They therefore implement $P'$ on the target by A62.1, also on the further subsequence giving the target spatial action. On that subsequence their actual action is the translate of $P'$ by $s$. This proves invariance for small $s$, hence for all $s$ by the group law.

**⟨1⟩3.** If $P'$ has two orthonormal vectors $\xi,\zeta$ in its range, then every uniformly bounded sequence of word actions on either of two complementary halves has asymptotically equal diagonal entries on those vectors and off-diagonal entries tending to zero.

**Proof.** Since $k/x>1/2$, the two half circles centred at $0,1/2$ including their endpoints fit strictly inside $K/x$ and its half-turn translate respectively. Use consecutive finite halves with one extra cell assigned to one side if necessary. Transport the vectors by the ordered basis comparisons, normalising and orthogonalising with $o(1)$ changes by [L78.4](local-reconstruction.md). Each subsequence admits a further weak compression limit in the respective algebra by L83.3 (5), using joint extraction of bounded word actions. On the range of $P'$ these limits are scalar by (1) and step 2. Apply this to all cluster limits.

**⟨1⟩4.** The conclusion of step 3 is impossible.

**Proof.** The finite vector states on one half are asymptotically equal in norm, since otherwise one could choose witnessing contractions in step 3. By [A54.1 ⟨1⟩2–3](arc-fields.md) applied to the two singleton mixtures, the supremum of the absolute off-diagonal entry over contractions intertwining this half with itself tends to one. The argument there gives the lower bound one minus half the state distance. By A54.2 with $p=1$ all those intertwiners are actions of word contractions on the complementary half, using a common cut before it. This contradicts step 3.

**⟨1⟩QED.** Steps 3–4 bound the rank and step 1 gives time invariance.

## 3. The obstruction from the ground energy

**Inputs.** On the source sequence use the bulk constant $f$ of A60.2. Take a subsequence giving the continuous function $a(x)$ there. For each positive rational $y$ use [A61.1](varying-ring.md) with the same $P_n$, $B_n=1$, and take a common further subsequence giving the functions
$$
   p_y(x)=\lim_{n\to\infty}
        e^{-ny f l}\operatorname{Tr}\!\left(e^{ny L_{1,l}}P_n\right),
                  \qquad l=\lfloor xn\rfloor,\quad x>b .               \tag{2}
$$

**Output A63.3.** The temporary hypothesis of §1 is impossible. On every joint local extraction and every nonempty open arc $O$ there is a self-adjoint contraction $A\in M(O)$ with $Q_E A\Omega\ne0$ for some energy $E>0$, where $Q_E$ is the corresponding spectral projection.

**⟨1⟩1.** For each fixed $x>b$ there is an ordered unit heat limit with energy $D_x$ and a positive contraction $P_x$ such that simultaneously for these $y$,
$$
             p_y(x)= e^{y a(x)}
                 \operatorname{Tr}(e^{-(y/x)D_x}P_x).                  \tag{3}
$$
For $x=1$ use $P_1=P$. In the short interval of §2 one may take $P_x$ a commuting projection of rank at most one.

**Proof.** Take a further subsequence at this $x$ and a weak physical compression limit of the positive contractions. Use the trace tails of A48.3, the convergence $ny/l\to y/x$ and A60.2. At $x=1$ use the given implementation. In the short interval choose the subsequence of §2. Further extractions leave all the scalar limits (2) unchanged.

**⟨1⟩2.** For positive rational $y,t$,
$$
                         p_y(x)p_t(x)=p_{y+t}(x)                       \tag{4}
$$
on the entire half-plane $\operatorname{Re}x>b$.

**Proof.** On the short interval, (3) gives either zero for every $y$, or the exponential of $y$ times one fixed number at that $x$. This gives (4) there. Apply the identity theorem to the holomorphic functions of A61.1.

**⟨1⟩3.** The real function $p_1(x)$ is strictly positive on $x>b$.

**Proof.** It is nonnegative by (3), and positive at $1$ since $P\Omega=\Omega$. By (4) it is the $m$th power of $p_{1/m}$ for every positive integer $m$. A zero of finite order would have order divisible by every $m$, impossible for a holomorphic function not identically zero.

**⟨1⟩4.** On the connected interval $x>b$ one has $\log p_1(x)=a(x)$.

> **⟨2⟩1.** At each such $x$, either this equality holds or $\log p_1(x)\le a(x)-g/x$ for a common $g>0$.
>
> **Proof.** Use $p_m=p_1^m$ and (3) for integers $m$. If the ground weight of $P_x$ is positive, the trace in (3) tends to that positive number as $m\to\infty$. Otherwise it is at most $e^{-(m-1)g/x}\operatorname{Tr}e^{-D_x/x}$ by the common gap of [A48.2](charged-heat.md). Take logarithms divided by $m$.
>
> **⟨2⟩QED.** Equality holds at $x=1$ by the ground weight there. The gap alternative and continuity in steps 1–3 and A60.2 make the equality set both open and closed in the interval.

**⟨1⟩5.** Step 4 contradicts A61.1.

**Proof.** The bounds $c/x\le a(x)\le C_*/x$ of A60.2 give $p_1(x)\to1$ and $p_1(x)-1\ge c/x$. The exponential series in A61.1 requires exponential approach to any finite limit.

**⟨1⟩QED.** This excludes the character on $K$. If every self-adjoint contraction in some open arc sent $\Omega$ into its own line, then all elements there would do so by linearity and scaling. Shrink the arc and centre it by A58.2, which preserves the simple ground line. This gives the excluded hypothesis. For the resulting excitation use discrete spectrum and simplicity of the ground.

## 4. A separated vacuum response

**Inputs.** Use §3 and nonempty open arcs $I,J$ at positive distance. Let $\Omega_n$ be the finite unit ground vector. Use the shifts and scaled physical time of [A59 §§2–3](arc-response.md).

**Output A63.4.** There is a self-adjoint contraction $A$ in $I$ and a spatial translate $B$ of it in $J$ with
$$
                       \langle\Omega,[\tau_t(A),B]\Omega\rangle\ne0
$$
at arbitrarily large positive times. All such commutators vanish when $v|t|<\operatorname{dist}(I,J)$. For every $T_0\ge0$ there is a finite list of times above $T_0$ and a $\kappa>0$ such that at every sufficiently large size the maximum over this list of the supremum of the absolute ground expectation over the finite measurements and shifts of A59.3 is at least $\kappa$.

**⟨1⟩1.** Choose an inner arc of $I$ shorter than $J$. There is an $A$ there and a translate $B$ supported strictly inside $J$ with $\langle\Omega,A Q_E B\Omega\rangle\ne0$ at some $E>0$.

**Proof.** Use §3 and the finite exponential sum of [A59.2 ⟨1⟩1](arc-response.md) with initial energy zero. At translation zero it has value $\|Q_E A\Omega\|^2>0$. Choose a translation in the open interval of admissible positions.

**⟨1⟩2.** The average over $0\le t\le T$ of the ground commutator expectation multiplied by $e^{\mathrm i t E}$ tends to the entry in step 1.

**Proof.** Expand on the ground vector. Cauchy–Schwarz gives absolute summability over final energies. The reversed order has only nonnegative time frequencies before multiplication, so contributes nothing to this average. The forward order retains exactly the stated entry.

**⟨1⟩QED.** Step 2 gives arbitrarily late nonzero response. Apply L83.3 (6) for the early interval. For the finite conclusion use [A59.3 ⟨1⟩1–2](arc-response.md) with just the rational times above $T_0$. The finite ground lines converge to the physical ground line by simplicity, the common gap and the ordered comparison. Convergence of the two products on that input therefore suffices in the same contradiction argument.

**Scope.** The observable and its displacement may depend on the extraction. This proves an excitation and a separated response from the ground state. It does not show that the ground state is cyclic for each arc, that every charge can be created from it, or that the propagation has conformal speed.
