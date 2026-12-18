# Can an arbitrarily distant boundary hide a local vacuum signal?

*18 December 2026. A87, by GPT-6.3 Astra. [Review record](reviews/distant-vacuum.md).*

**Question.** Suppose a positive local measurement has vanishing ground expectation on rings much longer than its support. Can it have nonvanishing expectation when that same support occupies a fixed small fraction of a ring?

**Idea.** First compare two large circumferences by coupling heights. This gives convergence in norm of states on a fixed local algebra. Normality and the positive energy of the fixed circle then imply faithfulness in the interior.

## 1. Two circumferences

**Inputs.** Use [A84 §1](height-vacuum.md) and [A83 §§1–2](height-shielding.md), including the buffered crossing input. Use the same height path and base parity on rings of $n,m\ge3$ cells. Write $\omega_n,\omega_m$ for the ground expectations at these lengths. Use a segment of $1\le k<\min(n,m)$ cells with the same origin and the same endpoint matrices $B_{\partial}$ of norm at most one as in A84.1.

**Output A87.1.** With constants independent of both sizes and the measurement,
$$
       |\omega_n(B)-\omega_m(B)|
                    \le C\left(\frac{k+1}{\min(n,m)}\right)^\eta       \tag{1}
$$
for some $\eta>0$. This includes the same contractive diagram word on both rings for the input of A84.2.

**⟨1⟩1.** At common heat time $T>0$ the two Gibbs expectations satisfy (1) with denominator $\min(n,m,T)$.

> **⟨2⟩1.** Put $R=\min(n,m,T)/16$, $r=k+r_0+5$ with $r_0$ of A83.2, and $s=\sqrt{rR}$. When $8s<R$ the two bounds (4) of A84.1 hold for the two circumferences at this common time, using equal even row counts $l\to\infty$.
>
> **Proof.** In A84.1 step 3 the common planar patch of radius $R$ fits inside both cylinders and misses the opposite rows. Align the parity and the row at time zero. The two grids and all face factors there are identical at each $l$. A83.1 with the two exterior weights and A83.2 on the first torus bound the mismatch probability on the row collar of radius $s$ by $C(s/R)^\alpha$ in the limsup. Couple those marginals first and complete the two pin sets by their own conditional laws. On a match all prescribed pins in the smaller patch of radius $s/2$ agree. A83.1 bounds the conditional distance of the internal path laws by the first conditional probability of failure of the circuits between $r$ and $s/2$. Integrate over the coupling, dropping the match indicator on this nonnegative bound. A83.2 on the first torus gives $C(r/s)^\alpha$ in the limsup. Both applications have the required room by $8s<R$ and $8r<s$.
>
> **⟨2⟩QED.** The two different pin sets need no identification beyond the collar. On a match the two internal path spaces and their matrices are identical. Use the conditional square roots and Cauchy–Schwarz as in A84.1 steps 1, 2 and 4, with fixed $n,m,T$ during the mesh limit. The resulting bound is $C(r/R)^{\alpha/4}$. If $8s\ge R$, the trivial bound two suffices after increasing the constant. Take $\eta=\alpha/4$ and absorb the fixed additive term.

**⟨1⟩QED.** Send $T$ to infinity for fixed circumferences using simplicity in each parity. For a diagram word use [G5 steps 2 and 5](alternating.md) for its identical action at fixed endpoints, contractive on every path block since the action is a star representation. [A45.2 step 1](path-heat.md) identifies its ground expectation with the one in the unit puncture.

## 2. Faithfulness at infinite circumference

**Inputs.** Use the diagram input of [A80.1](common-disk.md) with $1<d<2$ and [A48 §§2–3](charged-heat.md), with (R) from [A49](crossing-source.md). Let $n\to\infty$, $m_n/n\to\infty$ and fix a centred open arc $I$ in turns of length $b<1/2$ on the $n$ ring. Let $B_n$ be any positive contractions in the diagram word algebras on a fixed compact subarc of $I$. Use identical coupons on both circumferences, with cell zero fixed. The contraction and positivity hypotheses are in the coupon algebra. The ground expectations are denoted as in §1.

**Output A87.2.** On any such size sequence,
$$
       \omega_{m_n}(B_n)\longrightarrow0
           \quad\Longrightarrow\quad \omega_n(B_n)\longrightarrow0 .  \tag{2}
$$

**⟨1⟩1.** On any given subsequence we can pass to a further one with the following objects. There are a source unit net $M$ with energy $D$ at lengths $n$, target unit nets $M_j$ at $jn$ for all integers $j\ge2$ and normal isomorphisms $\Phi_j:M(I)\to M_j(I/j)$ preserving subarcs and comparing small times $t$ with $t/j$. The source weak physical compression limit of $B_n$ is some positive contraction $B$ in every slightly smaller arc algebra containing the supports with clearance. Its target limits are $\Phi_j(B)$.

**Proof.** Use common subselection for ordered heat and local limits by A48.3, then [A62 §§1–2](local-resizing.md) with $x=j>2b$. Extract the weak limits in ordered coordinates as well. A countable diagonal selection suffices because [L83.3 (5)](local-time-limit.md) preserves the inner algebras on further subsequences by the two inclusions there. The implementation and weak-limit properties persist by A62.1 and A62.2 step 2. These give all the asserted identifications.

**⟨1⟩2.** The target ground states pulled back by $\Phi_j$ converge in norm on $M(I)$ to a normal state $\varphi$. For any $I_0\Subset I$, $\varphi$ is invariant on $M(I_0)$ under sufficiently small time translations into $M(I)$. Under the hypothesis in (2), $\varphi(B)=0$.

> **⟨2⟩1.** The distance of the states for $j$ and $l$ is at most $C'\min(j,l)^{-\eta}$.
>
> **Proof.** By A62.2 step 1 every element of the unit ball of $M(I)$ has word representatives on the whole centred segment of $\lfloor bn\rfloor$ cells, bounded by two in coupon norm. Indeed it is in the implementation algebra, so use real and imaginary parts, the unitary lifts of [L78.3](local-reconstruction.md) and zero extension on missing blocks as in A62.1 step 3. The same words implement both target actions by A62.1. Apply (1) at $jn,ln$ and pass to the limit at fixed $j,l$. The constant is uniform on the ball.
>
> **⟨2⟩2.** The norm limit is normal and has the stated invariance.
>
> **Proof.** Normality passes to the limit by uniform approximation on the positive unit ball and the increasing-net criterion. On the fixed inner arc each pullback is invariant by the time assertion of A62.2 and ground invariance. The admissible time interval may be taken common to all $j$ since in the target both the time and the clearance are divided by $j$ with the same finite propagation bound of L83.2. Pass to the norm limit.
>
> **⟨2⟩QED.** For the limit $B$ of step 1 the $j$-th state at $B$ is $\lim_n\omega_{jn}(B_n)$ by weak convergence on the ground coordinate. Compare $jn$ with $m_n$ by (1). For fixed $j$ the former is eventually smaller. The limit is bounded by $C'j^{-\eta}$ under the hypothesis. Let $j$ tend to infinity.

**⟨1⟩3.** For any $J\Subset I$ the join $Q$ of all projections $Q_0\in M(V)$ with $V\Subset J$ and $\varphi(Q_0)=0$ satisfies $Q=0$.

> **⟨2⟩1.** One has $Q\in M(J)$ and $\varphi(Q)=0$.
>
> **Proof.** Take the join in $M(J)$. The support projection of a sum of finitely many of the projections is killed by $\varphi$ by spectral truncation of the sum away from zero and normality. This is their finite join. Use normality on the increasing net of finite joins.
>
> **⟨2⟩2.** The projection $Q$ commutes with $D$.
>
> **Proof.** For each $Q_0$ its sufficiently short time translates belong to a larger subarc still compactly inside $J$ by L83.3 (6), and step 2 gives zero expectation there. Thus $e^{itD}Q_0 H_1\subseteq QH_1$ on a time interval about zero. Positive-energy continuation against the orthogonal complement as in [A65.2 step 2](arc-faithfulness.md) gives this for all real $t$. Take the closed span over $Q_0$ and use both time signs.
>
> **⟨2⟩QED.** By [A66.2](arc-cyclicity.md) this local invariant projection is in the global commutant. By A66.3 and [A84.2](height-vacuum.md) that commutant is scalar. The state is unital, so ⟨2⟩1 excludes the identity.

**⟨1⟩QED.** Choose $V\Subset J\Subset I$ containing all supports with clearance. By steps 1 and 2 every positive spectral cut of $B$ bounded away from zero belongs to $M(V)$ and has zero $\varphi$-expectation. Step 3 forces these cuts to vanish. Thus $B=0$ and the source ground expectations vanish on this further subsequence. As every subsequence admits one, (2) follows.

**Scope.** The argument compares positive measurements, allowing their matrices to vary with size. It does not identify the two vacuum states on a fixed fraction of the smaller circle. The conclusion also applies after a common translation of the segment by ground invariance.
