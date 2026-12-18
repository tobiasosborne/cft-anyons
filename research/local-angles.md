# Does moving a local observable depend on how the angle is rounded?

*18 December 2026. A64, by GPT-6.3 Astra. [Review record](reviews/local-angles.md).*

**Question.** The spatial lift of [A58](spatial-lift.md) chose particular shifts and allowed an internal action after one turn. Can different choices affect a local neutral measurement?

**Idea.** Translate a second copy of the word. At separated positions, the empty columns in the turned trace absorb a sublinear change in displacement. In each fixed pair of energy blocks the continuous lift has only finitely many frequencies. This takes the comparison back to coincident positions. Changing the ring length removes the need to fit two disjoint copies.

## 1. Two separated copies

**Inputs.** Use [A48 §§2–3](charged-heat.md), [A58 §2](spatial-lift.md), [A60 §2](cup-pressure.md) and [A61 §1](varying-ring.md) with their hypotheses on the uniform cups, crossings and $\mathcal D>1$. Write $\sigma_{z,n}^j(A)=U_{z,n}^j A U_{z,n}^{-j}$ for the lattice translation in [A2](annulus-lattice.md). Let $A_n$ be word contractions on at most $bn$ consecutive cells, $0<b<1/2$. For $\beta>0$ define
$$
     F_{z,n}(j,\beta)=\operatorname{Tr}\left(
        e^{-\beta D_{z,n}/2} A_n^* e^{-\beta D_{z,n}/2}
                          \sigma_{z,n}^j(A_n)\right).
$$
A word inside a trace denotes its corresponding action.

**Output A64.1.** If the displacement fractions $j_n/n$ lie in a fixed compact subinterval of $(b,1-b)$ and $r_n/n\to0$, then
$$
       F_{z,n}(j_n+r_n,\beta)-F_{z,n}(j_n,\beta)\longrightarrow0        \tag{1}
$$
for each $\beta>0$, uniformly in the word choices.

**⟨1⟩1.** Rotate the grid at $T=n\beta$, with even mesh count and insertions half a time circle apart. Use the bulk-normalised transfer $S_w$ of [A61.1 ⟨1⟩2](varying-ring.md). The turned bulk-normalised two-point trace is the mesh limit of
$$
               \operatorname{Tr}\big(V_w S_w^h W_w S_w^k\big),
$$
where $V_w,W_w$ are inserted strips, each with Hilbert–Schmidt norm bounded in upper mesh limit independently of the words at large $n$. The integer gaps satisfy $h,k\ge\epsilon n$ for some $\epsilon>0$. Changing $j_n$ by $r_n$ changes the gaps by $r_n,-r_n$ in one order and keeps the strips fixed.

**Proof.** By simultaneous translation place the first word at the first cell. Pad both words to length $\lfloor bn\rfloor$. Use [A52.2 ⟨1⟩2–3](turned-ring.md) to compose at the column midpoints. The transverse seam can be taken between the marked rows. A change of column leaves the row within its strip unchanged. Each norm is bounded by the reflected two-strip comparison of A61.1 step 2 at its own row, on circumference $2\lfloor bn\rfloor$. The gap bounds follow from the strict margins. Round-off changes none of the asserted positive fractions for large $n$.

**⟨1⟩2.** In upper mesh limit $\|S_w^h\|$ is uniformly bounded and $\|S_w^{h+r_n}-S_w^h\|\to0$ as $n\to\infty$, and likewise for the other gap and either sign.

**Proof.** By A61.1 step 2 the trace of $S_w^n$ is bounded in upper mesh limit uniformly for large $n$. Thus at sufficiently fine mesh at each such size a positive eigenvalue is $e^{\gamma/n}$ with $\gamma$ bounded above by a common constant. Both exponents $h/n,(h+r_n)/n$ lie in $[\epsilon/2,2]$ eventually. On this interval $e^{u\gamma}$ and its $u$-derivative are uniformly bounded for all such $\gamma$, including arbitrarily negative ones. Use the mean value theorem. Zero eigenvalues contribute zero.

**⟨1⟩QED.** Change the gaps one at a time using the Hilbert–Schmidt norms of the inserted strips and operator norms for the empty powers. Steps 1–2 give a bound tending to zero. Apply the fixed inverse reading matrix from A52.1. Passing from bulk to ground subtraction multiplies by $e^{-T(\Lambda_n-fn)}$, bounded by A60.2. The mesh limit is always taken before the size limit.

## 2. A momentum bound on matrix elements

**Inputs.** Now allow any $0<b<1$ and keep $r_n=o(n)$. In simultaneous eigenbases of $D_{z,n}$ and $U_{z,n}$, let $E_i$ denote energies and $k_i$ momenta modulo $n$ in the convention of A2 item 3. Thus $k_i-k_j$ is integral. Write $|m|_n$ for distance to $n\mathbb Z$.

**Output A64.2.** For every fixed $\beta>0$,
$$
       \sup_{A_n}\left\|e^{-\beta D_{z,n}/4}
              \big(\sigma_{z,n}^{r_n}(A_n)-A_n\big)
                  e^{-\beta D_{z,n}/4}\right\|_2\longrightarrow0.       \tag{2}
$$
For each finite $E$,
$$
    \lim_{K\to\infty}\limsup_{n\to\infty}
       \sup_{A_n}\sum_{\substack{E_i,E_j\le E\\ |k_i-k_j|_n>K}}
                        |(A_n)_{ij}|^2=0 .                              \tag{3}
$$
Both suprema are over the word contractions on at most $bn$ consecutive cells. The bounds hold simultaneously for the finite list of punctures.

**⟨1⟩1.** If $b<1/2$, equation (2) holds.

> **⟨2⟩1.** From arbitrary word choices on any subsequence, extract an ordered heat limit with weak physical compression $A$ of the words, unitary implementation $G$ of the shifts $r_n$ and the lift $V(s)$ of A58.2. Suppress $z$ on these limits and write $D$ for the physical energy.
>
> **Proof.** Use A48.3, weak compactness on bounded balls and the finite-block compactness in A58.2 step 1 for the shifts and their adjoints. Take the lift on the common further subsequence. The unitaries $G,V(s)$ commute with $D$ and each other by implementation of products, since the finite shifts commute.
>
> **⟨2⟩2.** With $B=GAG^*-A$, for every $b<s<1-b$ and every $\beta>0$,
> $$
>      \operatorname{Tr}\left(
>          e^{-\beta D/2} A^* e^{-\beta D/2} V(s) B V(s)^*\right)=0 .
> $$
>
> **Proof.** Take $j_n(s)$ implementing $V(s)$ in (1). The shift implementations give weak convergence of the conjugated words by testing on physical vectors. Truncate both heat factors in ordered coordinates. Trace-norm convergence of each heat and boundedness of the remaining factors make the truncation errors uniformly small. On the finitely many retained coordinates use entry convergence. Equation (1) gives the result.
>
> **⟨2⟩3.** This identity holds also at $s=0$.
>
> **Proof.** Group the two energy indices by their sum. Each group is finite, and the sums have no finite accumulation by trace-class heat. The series is absolutely convergent at every $\beta>0$ by the two heat factors. At any fixed admissible $s$, multiply by the inverse of the leading exponential in $\beta$ and send $\beta$ to infinity. Domination by the series at a fixed positive parameter shows that the leading coefficient vanishes. Repeat in increasing order. For each sum the coefficient is a finite exponential sum in $s$ by A58.2. Its vanishing on the open interval gives vanishing at zero.
>
> **⟨2⟩QED.** The squared norm in (2) for the chosen word is $2\operatorname{Re}(F_{z,n}(0,\beta)-F_{z,n}(r_n,\beta))$ since shifts preserve heat. Its limit is zero by the same two-heat truncation and ⟨2⟩3. Every sequence of choices admits this further subsequence, giving the uniform assertion.

**⟨1⟩2.** Equation (2) holds for the full range $b<1$.

**Proof.** Align the word and its translate in one common segment of length at most $bn+|r_n|+2$ on the unwrapped line, then put this segment on the ring. This uses only simultaneous conjugation by a translation. Let $W_n$ be half their difference, a word contraction in this segment by A2. Apply A61.1 to $W_n^*,W_n$ with $y=\beta$. At circumference $l=\lfloor xn\rfloor$, $x>3$, the translated copies fit the short-support case of step 1 on that ring, with shift $r_n=o(l)$ and physical parameter $n\beta/l\to\beta/x$. The change to the varying parameter preserves the zero limit by monotonicity of the weighted sum of squared entries, using any fixed smaller positive parameter. The bulk factor is bounded there by A60.2. Every extracted analytic limit therefore vanishes for $x>3$, hence at $x=1$ by the identity theorem. At $x=1$ remove the bounded bulk conversion and restore the factor of two. Take arbitrary word choices and subsequences as in step 1.

**⟨1⟩3.** Equation (3) follows.

**Proof.** The dimension through $E$ is bounded uniformly in size and sector by A48.2. Failure would therefore give words and pairs of eigenvectors with entries bounded away from zero and $m_n=|k_i-k_j|_n\to\infty$ on a subsequence. Take $r_n=\lceil n/(4m_n)\rceil$, set to zero elsewhere. Then $r_n=o(n)$ and $m_n r_n/n\in[1/4,3/4]$. The phase difference from one has modulus at least $\sqrt2$, and the two heat factors cost at most the fixed attenuation $e^{-\beta E/2}$. This contradicts (2).

**⟨1⟩QED.** Steps 1–3 prove the two claims. The sector list is finite.

## 3. The resulting circle action

**Inputs.** Use any joint extraction of A48.3 with local algebras as in [L83.3](local-time-limit.md). Let $\mathcal M$ be the von Neumann algebra generated by all proper open arc algebras with positive-length complement. Fix any lift $V(s)$ from A58.2 on this net and work on its common implementing subsequence.

**Output A64.3.** The adjoint action of $V(s)$ on $\mathcal M$ depends only on $s$ modulo one. On the chosen subsequence any integers $j_n$ with $j_n/n\to s$ modulo one give the same translated action on local word representatives converging on physical inputs with adjoints, provided the words lie in a common proper arc with positive-length complement. This also fixes the adjoint actions of lifts extracted further there. On the closed space generated from the unit ground by $\mathcal M$ the shifts themselves implement a strongly continuous circle representation for any such rounding.

**⟨1⟩1.** Every physical unitary cluster limit of shifts by $o(n)$ cells commutes with $\mathcal M$.

**Proof.** For each represented inner generator, (2) forces unchanged matrix entries on all retained coordinates upon conjugation, since both heat weights are bounded away from zero there for each fixed pair. Convergence on physical inputs with adjoints of the shifts gives the conjugated operator as that weak limit. The conclusion passes to the von Neumann algebra generated by these operators. Use the joint decomposition of A48.3, with identical actions on the seam copies.

**⟨1⟩2.** At any fixed angle $s$, all cluster adjoint actions on this subsequence agree with conjugation by $V(s)$ on $\mathcal M$.

**Proof.** Adjust $j_n$ by whole turns to have $j_n/n\to s$ as real numbers. These turns give sector scalars by A1 and have trivial adjoint action on all neutral words. Subtract the shifts implementing $V(s)$ on the chosen subsequence. The differences are sublinear, so each subsequence admits a further one with the difference shifts converging on the finite blocks as in A58.2. Their joint unitary limit commutes with $\mathcal M$ by step 1. Multiply with the implementing shifts and use [L78.3–4](local-reconstruction.md) on any convergent local representatives. This gives convergence to the stated action on physical inputs with adjoints. The physical limit of such representatives belongs to $\mathcal M$ by the weak side of L83.3 (5) after a slight enlargement. Applying the same argument to the inner generators proves the assertion for all lifts extracted further.

**⟨1⟩3.** On the cyclic space of the unit ground the shifts themselves implement $V(s)$ for every indicated choice of rounding.

**Proof.** Each finite unit shift fixes its ground vector. Indeed the adjacent matching is invariant by rotation of identical unit insertions and has nonzero ground overlap by [A45.2 ⟨1⟩1](path-heat.md) and [A46.1 ⟨1⟩2](path-excitation.md). Simplicity gives the phase one. Every cluster unitary in step 2 thus fixes the limiting unit ground, as does $V(s)$. They agree on every vector $A\Omega$, $A\in\mathcal M$, by step 2. Pass to the closure by unitarity, also for the adjoints by reversing the shifts.

**⟨1⟩QED.** The lift preserves $\mathcal M$ by A58.2. Compare to exactly $n$ cells at $s=1$ in steps 2–3. The adjoint action on $\mathcal M$ and the representation on the indicated cyclic space factor through the circle. Strong continuity follows from A58.2.

**Scope.** This bounds differences of momenta visible to proper neutral arcs. Absolute momenta of states outside the generated ground space, and the action on charged fields between different punctures, require separate arguments. The claim does not compare unrelated implementing subsequences.
