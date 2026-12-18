# Does one arc respond to another in real time?

*18 December 2026. A59, by GPT-6.3 Astra. [Review record](reviews/arc-response.md).*

**Question.** Could the nontrivial local operators of [A55](arc-nontrivial.md) still be frozen? Can a measurement in one prescribed arc give a nonzero thermal commutator with a measurement in another?

**Idea.** A frozen local projection would have identical distant copies. At high temperature clustering would force its probability close to zero or one, uniformly in the projection. If the whole arc were frozen it would have a minimal projection carrying almost all the thermal weight. Endpoint exchange rules that out. A moving observable then has an energy transition, and its overlap with a translated copy cannot vanish on an interval of positions.

## 1. No frozen arc

**Inputs.** Use the uniform cup hypotheses of [A48 §§2–3](charged-heat.md), including buffered crossings, with a nonunit simple in $\mathcal C$. On any of the joint local extractions there use the unit puncture $H_1$, $D=D_1$, $\tau_t(A)=e^{itD}Ae^{-itD}$, $Z(\beta)=\operatorname{Tr}e^{-\beta D}$ and $\omega_\beta(A)=\operatorname{Tr}(e^{-\beta D}A)/Z(\beta)$. Write $M(I)=\mathcal A_1(I)$ for the neutral net restricted to this space and $\alpha_x$ for the spatial action of [A58 §2](spatial-lift.md). Use [A56 §2](arc-clustering.md) and [A57 §2](endpoint-exchange.md) with those inputs. Lengths are fractions of a full turn.

**Output A59.1.** Every nonempty open arc $I$ has a self-adjoint contraction $A\in M(I)$ with $Q_E A Q_F\ne0$ for some spectral projections of $D$ at $E<F$.

**⟨1⟩1.** Each self-adjoint contraction of $M(I)$ for $I\Subset I'$ with $I'$ a proper arc has self-adjoint word contractions in $I'$ implementing it on physical inputs with adjoints.

**Proof.** Use [L78.3](local-reconstruction.md) on the unit copy alone with the word actions in $I'$. Its algebra of implemented actions is a von Neumann algebra containing all the restricted inner generators in [L83.3 (5)](local-time-limit.md). Thus it contains $M(I)$. For a self-adjoint contraction $A$ use the unitary representatives of $A+\mathrm i(1-A^2)^{1/2}$ from L78.3 and take their real parts. At finite size the word action is a representation of a finite sum of matrix blocks by A2 of [the annulus](annulus-lattice.md). Lift contractions to word contractions by zero on the kernel blocks.

**⟨1⟩2.** Suppose $I$ has length less than $1/10$ and $P\in M(I)$ is a projection fixed by $\tau_t$ for all $t$. Then $\alpha_x(P)=P$ for every real $x$.

> **⟨2⟩1.** $[P,\alpha_x(P)]=0$ for all $x$.
>
> **Proof.** Both operators preserve each finite-dimensional eigenspace of $D$ because $\alpha_x$ commutes with time. On it each matrix entry of the commutator is a finite sum of exponentials in $x$ by A58.2. The commutator vanishes on an open interval around $1/2$ by spatial covariance and locality. Each entry vanishes identically by analyticity. Trace-class heat gives a complete sum of these eigenspaces.
>
> **⟨2⟩QED.** On each eigenspace the translated projections commute pairwise by ⟨2⟩1 and the group law. Two different commuting projections have distance one. Norm continuity on this finite-dimensional space forces the family to be constant. Sum over the eigenspaces.

**⟨1⟩3.** For all such $P$ and all sufficiently small $\beta>0$,
$$
            \omega_\beta(P)(1-\omega_\beta(P))\le K e^{-c/\beta} .       \tag{1}
$$
The constants and temperature threshold are common to these projections.

**Proof.** Use step 2 to place the same projection in $M(I+1/2)$. Enlarge both arcs concentrically to length $1/8$ and use step 1 in each. The two word lengths and gaps are all at least $N/10$ after padding for sufficiently large $N$. Apply A56.2 first at fixed $\beta$ small enough for its aspect requirement and then at large $N$. The product tends on physical inputs to $P^2=P$ by L78.3. All three expectations converge by trace-norm heat convergence and finite-rank approximation of the physical Gibbs state. This gives (1) with the fixed fractions absorbed in $c$.

**⟨1⟩4.** If the whole of $M(I)$ were fixed pointwise by time, it would contain a projection $P$ with $P M(I) P=\mathbb C P$ and $\omega_\beta(P)\to1$ as $\beta\downarrow0$.

> **⟨2⟩1.** On a common interval $0<\beta<\beta_0$, every projection has weight either always below $1/10$ or always above $9/10$.
>
> **Proof.** Make the bound in (1) smaller than $9/100$. For each projection the weight is continuous on the interval by trace-class heat at every positive time.
>
> **⟨2⟩2.** There is an inclusion-minimal projection of the second kind.
>
> **Proof.** The identity qualifies. At one fixed temperature in the interval any decreasing chain has infimum of weight at least $9/10$ by normality of the Gibbs state on the von Neumann algebra. The infimum is still of the second kind by ⟨2⟩1. Apply Zorn's lemma with the reversed order.
>
> **⟨2⟩QED.** This projection cannot split into two nonzero orthogonal projections in $M(I)$, since both would have to be of the first kind. The spectral projections of self-adjoint elements in the corner therefore force scalarity. Apply (1) once more for convergence to one.

**⟨1⟩QED.** The conclusion of step 4 contradicts A57.2 for this time-invariant projection. Thus on each such small arc some self-adjoint contraction is not fixed, by taking a real or imaginary part and rescaling. If every off-diagonal energy block were zero it would be fixed. Take the adjoint block as needed and use isotony to cover any nonempty arc.

## 2. Response at separated locations

**Inputs.** Use §1 with two nonempty open arcs $I,J$ at positive distance. Let $v$ be the speed bound of [L83.2–3](local-time-limit.md) as applied in A48.3. Keep the same choice of spatial lift.

**Output A59.2.** There are self-adjoint contractions $A\in M(I)$ and $B=\alpha_x(A)\in M(J)$ for which
$$
                       \omega_\beta([\tau_t(A),B])\ne0                 \tag{2}
$$
at arbitrarily large positive $t$ for each $\beta>0$ outside a discrete exceptional set. This set misses all sufficiently large $\beta$. For $v|t|<\operatorname{dist}(I,J)$ the commutator is zero for all such local observables.

**⟨1⟩1.** Choose an inner arc $I_0\Subset I$ shorter than $J$, and $A,E,F$ from §1 on $I_0$. For some $x$ with $I_0+x\Subset J$,
$$
                      \operatorname{Tr}(Q_E A Q_F\alpha_x(A))\ne0 .
$$

**Proof.** The trace is a finite exponential sum in $x$ by A58.2 on the two energy blocks. At zero its value is $\|Q_E A Q_F\|_2^2>0$. It cannot vanish on the open interval of admissible translations. Fix such $x$ and $B$.

**⟨1⟩2.** Put $\nu=F-E>0$ and use $Q_y=0$ for absent energies. The mean over $0\le t\le T$ of $e^{\mathrm i\nu t}\omega_\beta([\tau_t(A),B])$ tends as $T\to\infty$ to
$$
         \frac{1-e^{-\beta\nu}}{Z(\beta)}
             \sum_{y\in\operatorname{spec}D}
             e^{-\beta y}\operatorname{Tr}(Q_y A Q_{y+\nu}B).           \tag{3}
$$

**Proof.** Expand in an orthonormal energy basis. For each initial vector the sum over final vectors of the absolute products of the two matrix elements is at most one by Cauchy–Schwarz. This applies to both orders. The heat trace therefore gives absolute convergence, uniform in real time. Averaging keeps just transitions at the displayed difference. Interchanging the indices in the reversed order gives the second weight $e^{-\beta(y+\nu)}$.

**⟨1⟩3.** The coefficient (3) is nonzero for the claimed temperatures.

**Proof.** The sum is holomorphic for $\operatorname{Re}\beta>0$ by local uniform absolute convergence from step 2. By step 1 there is a least energy $y_*$ with nonzero coefficient in that sum. Multiply by $e^{\beta y_*}$ and send real $\beta$ to infinity. The higher terms tend to zero by domination at any fixed positive inverse temperature. Hence the sum is nonzero eventually and its zeros on the open positive axis are isolated. The prefactor is strictly positive there.

**⟨1⟩QED.** If the commutator expectation vanished for all sufficiently late times the mean would tend to zero. This contradicts steps 2–3. The early-time assertion follows by fitting an open enlargement of $I$ disjoint from $J$ in L83.3 (6) and applying locality.

## 3. A test before taking the limit

**Inputs.** Use the same hypotheses as §2 on the finite rings. Let $W\subset(0,\infty)$ be any nonempty open interval of inverse temperatures and $T_0\ge0$. Use the unit finite Gibbs state $\omega_{1,N,\beta}$, scaled evolution $\tau_{N,t}$ and positive shift $U_N$ from A48 and A2.

**Output A59.3.** There exist a finite list $\mathcal L$ of pairs $(\beta,t)\in W\times(T_0,\infty)$ and a constant $\kappa>0$ such that at every sufficiently large size
$$
   \max_{(\beta,t)\in\mathcal L}\ \sup_{A_N,j}
   \left|\omega_{1,N,\beta}
          ([\tau_{N,t}(A_N),U_N^j A_N U_N^{-j}])\right|\ge\kappa .      \tag{4}
$$
Use self-adjoint word contractions supported in $I$ whose indicated translates are supported in $J$.

**⟨1⟩1.** If the assertion fails, there is a sequence of sizes tending to infinity on which the supremum tends to zero at every rational pair in the indicated open rectangle.

**Proof.** Enumerate these pairs. At stage $m$ choose a larger size with the maximum for the first $m$ pairs below $1/m$. Failure of (4) allows arbitrarily large such sizes.

**⟨1⟩2.** On a subsequence one fixed rational pair has a nonzero limiting response for some allowed representatives.

**Proof.** Take the extraction of A48.3 and apply §2 and the further subsequence of A58.2. Choose a rational $\beta\in W$ outside the isolated zeros and then a rational $t>T_0$ with nonzero response by continuity in time. Place the representatives of §1 step 1 in a slightly larger arc around $I_0$ still compactly inside $I$ and whose translate by $x$ is compactly inside $J$. Their translates by $j_N(x)$ are eventually supported in $J$. A58.2 and [L60 §2](thermal-probes.md) give convergence of the two products on physical inputs with adjoints. As in §1 step 3 the finite Gibbs expectations converge.

**⟨1⟩QED.** The pair of step 2 contradicts step 1.

**Scope.** The proof is existential. The finite list, a detecting coupon and the first arrival time are not computed. The inverse-temperature range can be arbitrarily cold, but (3) can tend to zero at zero temperature. A vacuum response, the exact propagation speed, uniqueness across sizes and conformal covariance remain separate questions.
