# Can we choose a bond from the preceding lattice alone?

*17 December 2026. A25, by GPT-6.3 Astra. [Reviewed by Opus 5.5](reviews/local-pressure.md).*

**Question.** The annulus fits of [A11 §2](annulus-inverse.md) and [A14 §2](annulus-form.md) prescribe packets and rates. Can we instead fit one density to several rings and strips, using only the preceding finite states and the refinement?

**Proposed rule.** Refine the Gibbs state, then choose the allowed local interaction whose Gibbs state minimises the relative entropy from that transported state. Keep the energy differences between sectors. Prescribe the model spaces, the energy convention at boundaries and the physical time unit beforehand. The choice of refinement still matters.

## 1. One step

**Inputs.** Use the finite direct sum and isometry $V$ of [A23 §1](joint-heat.md), a fixed coarse density matrix $\rho$ of trace one and $\sigma=V\rho V^*$. At the next size take a Hermitian affine matrix
$$
          H(b)=H_0+\sum_{j=1}^m b_j L_j
$$
on the entire sum, with real $b$ in a nonempty compact convex set $C$. Each $L_j$ can sum translates of one word density across all geometries, including its endpoint or seam prescriptions. Exact linear intertwining equations and the positive matrix condition [A24 §2 (C)](turned-strip.md) are allowed. Fix $\beta>0$ and use the ordinary matrix trace with $0\log0=0$. Define
$$
 \tau_b=\frac{e^{-\beta H(b)}}{\operatorname{Tr}e^{-\beta H(b)}},
 \qquad
 \Phi(b)=\operatorname{Tr}\sigma\log\sigma+
             \beta\operatorname{Tr}\sigma H(b)+\log\operatorname{Tr}e^{-\beta H(b)} .
$$
Only a scalar common to the entire sum cancels automatically.

**Output A25.1.** A minimiser exists. All minimisers have the same Hamiltonian modulo a scalar. The test for $b$ to minimise is
$$
 \sum_j(c_j-b_j)\operatorname{Tr}((\sigma-\tau_b)L_j)\ge0
                       \quad(c\in C).                                  \tag{1}
$$
In the interior this matches all the listed moments. For every $b$,
$$
  \|\sqrt{\tau_b}-V\sqrt{\rho}\,V^*\|_2^2
       \le -2\log \operatorname{Tr}(\sqrt\sigma\sqrt{\tau_b})
       \le\Phi(b).                                                       \tag{2}
$$

**⟨1⟩1.** Along any line with derivative $L$ of $H$, the derivatives of $\Phi$ are
$$
 \beta\operatorname{Tr}((\sigma-\tau_b)L),\qquad
 \beta^2\int_0^1\operatorname{Tr}
       (\tau_b^s L^\circ\tau_b^{1-s} L^\circ)\,ds,
 \quad L^\circ=L-\operatorname{Tr}(\tau_b L)1 .
$$

**Proof.** Differentiate the exponential by integrating its single insertion of $-\beta L$ over the split parameter $s$. This finite identity follows by termwise differentiation of the power series and integration of monomials. Cyclicity gives the derivative of the logarithm. Differentiating the normalised state inserts the centring term from the denominator.

**⟨1⟩2.** The objective is strictly convex along every nonscalar Hamiltonian direction.

**Proof.** The integrand in ⟨1⟩1 is $\|\tau_b^{s/2}L^\circ\tau_b^{(1-s)/2}\|_2^2$. Both powers are invertible. Compactness gives existence by continuity. The segment between two minimisers is constant by convexity, so its Hamiltonian difference is scalar. Taking the derivative at the first end of each segment gives (1), sufficient by convexity.

**⟨1⟩3.** Equation (2) holds even for singular $\sigma$.

**Proof.** Let $p_i,q_j$ be eigenvalues of $\sigma,\tau_b$ in bases $u_i,v_j$. The numbers $p_i|\langle u_i,v_j\rangle|^2$ for $p_i>0$ sum to one. In this distribution the mean of $\sqrt{q_j/p_i}$ is the overlap, and that of $\log(p_i/q_j)$ is $\Phi(b)$. Apply Jensen to $-2\log$. The squared distance is twice one minus the overlap since $\sqrt\sigma=V\sqrt{\rho}V^*$ and both roots have norm one. Use $1-x\le-\log x$.

**⟨1⟩QED.** Steps 1–3 give the assertions. At an interior point use both signs of each coordinate in (1).

## 2. What the fit can certify

**Inputs.** Start with a finite minimum-zero Hamiltonian. At each step take its actual Gibbs state at the same $\beta$, a chosen isometry and the next allowed affine family. Subtract the single minimum after choosing the next Hamiltonian. Write $\phi_k$ for the achieved objective and $d_k$ for the [A15 §1](annulus-overlap.md) distance.

**Output A25.2.** If $\sum_k\sqrt{\phi_k}<\infty$, A15 holds. For (common) surviving channels and a thermal response one may replace the remaining distance sum in A23.1 and [A16 §2](annulus-response.md) by $\sum_{l\ge k}\sqrt{\phi_l}$ under their other hypotheses. With exact transport of a bounded generator and its adjoint the consistency test A23 (1) follows. The output test A23 (2) is still separate. At a stationary choice of the refinement under $V\mapsto e^{tK}V$ with $K^*=-K$ and $H$ held fixed,
$$
                    \operatorname{Tr}\sigma[H,K]=0.                    \tag{3}
$$

**⟨1⟩1.** $d_k\le\sqrt{\phi_k}$, and for $A_{k+1}V_k=V_k A_k$ the adjacent distance in A23 (1) is at most $\|A_{k+1}\|d_k$.

**Proof.** Apply (2). The operator difference equals $A_{k+1}(B_{k+1}-V_kB_kV_k^*)$. Use the Hilbert–Schmidt ideal bound, and likewise for the adjoint under its own intertwining hypothesis.

**⟨1⟩2.** Equation (3) is the stationarity condition along the stated path.

**Proof.** Only $\beta\operatorname{Tr}(\sigma H)$ varies. Its derivative is $\beta\operatorname{Tr}([K,\sigma] H)=\beta\operatorname{Tr}(\sigma[H,K])$. This is the local test of [A17 §1](detail-energy.md) for a permitted generator, now at a variational optimum.

**⟨1⟩QED.** Apply A15.1 and telescope the adjacent estimates of ⟨1⟩1. The two tail substitutions are upper bounds. Use ⟨1⟩2 for the last assertion.

**Diagnostic and limits.** The objective can be stricter than the heat test. It charges the energy of the transported states, including small components at very high energy. It can also favour a frozen family. Use the channel probabilities, product tests and a separated response as independent conditions. The optimisation is convex at one step with the preceding state and isometry fixed. Changing the isometry, optimising all levels at once, or insisting that one coefficient work at every size are different problems. A unique minimiser at one step does not establish a fixed point of this procedure.

## 3. Why the optimum can freeze

**Inputs.** Use the generated closed paths of [G5 §§1–2](alternating.md), with $d=d_u>1$, $Y=u\bar u$, even fine count $N\ge4$, internal and boundary projections $p_j,q_j$ of [A17 §3](detail-energy.md) and $\lambda=d^{-2}$. Let $P=\sum_j p_j$, $Q=\sum_j q_j$, and choose $H(g)=-s(aP+gQ)$ with $s,a>0$ fixed for this fit and $0\le g\le G$, $G>0$. Use §1 with this one geometry and any transported state $\sigma$. Write $M_{bc}=\dim\operatorname{Hom}(c,bY)$ for the cell transition matrix, $T=M+(e^{\beta s a}-1)1$ and $Z_0=\operatorname{tr}(T^N)$. Here $1$ in a matrix formula is the identity.

**Output A25.3.** A positive boundary coupling is chosen exactly when
$$
 \frac{\operatorname{Tr}(\sigma Q)}{N}>
 \lambda+\frac{\operatorname{tr}((M-\lambda M^2)T^{N-2})}{Z_0}
 \ \ge\ \lambda .                                                       \tag{4}
$$
Under bare alternating vacancy insertion the **unique** minimiser is $g=0$ at every step whatever the coarse state. In the half-$E_8$ example with $s=N$, $a=1$ the resulting tower freezes as in A17.4.

**⟨1⟩1.** $M$ is positive semidefinite with all eigenvalues at most $d^2$.

**Proof.** By G5 items 1–2 and rigidity, $M=BB^{\mathsf T}$ with $B$ the incidence matrix from even to odd vertices. The adjacency on both colours has norm $d$, so $\|B\|=d$.

**⟨1⟩2.** At $g=0$ the ordinary trace of the unnormalised Gibbs operator is $Z_0$, and the right side of (4) is $\operatorname{Tr}(\tau_0 Q)/N$.

> **⟨2⟩1.** The one-cell matrix of $e^{\beta s a p}$ on path multiplicities is $T$.
>
> **Proof.** By “matrix” here take the ordinary trace on each space $\operatorname{Hom}(c,bY)$. Identity contributes $M$ and $p$ selects exactly the unit summand. Products on consecutive disjoint words multiply their trace matrices by resolving the intermediate height. Closing the path takes the ordinary matrix trace, giving $Z_0$.
>
> **⟨2⟩2.** For the two cells adjacent to the tested boundary, the trace matrix of $(q-\lambda 1)e^{\beta s a(p_1+p_2)}$ is $M-\lambda M^2$.
>
> **Proof.** Expand the two commuting exponentials using $p_i^2=p_i$. Every term containing a $p_i$ vanishes in the trace by cyclicity and $p_i q p_i=\lambda p_i$, since the other projection commutes with $p_i$. The image object of $q$ is $u\bar u=Y$ by G5 item 4. Thus $q$ alone contributes $M$, and the two-cell identity contributes $M^2$.
>
> **⟨2⟩QED.** Insert the remaining $N-2$ factors from ⟨2⟩1 after ⟨2⟩2. The trace is cyclic at every boundary. Use ⟨1⟩1 to see that $M-\lambda M^2$ and $T^{N-2}$ are commuting positive matrices.

**⟨1⟩3.** $Q$ is nonscalar and the derivative of the objective at zero is $\beta s(\operatorname{Tr}(\tau_0 Q)-\operatorname{Tr}(\sigma Q))$.

**Proof.** A unit all-cup vector has every boundary expectation $\lambda$. Project it onto $q_1$ and normalise, which is possible since $\lambda>0$. The selected expectation becomes one. Every other boundary still meets an untouched cup, so its expectation remains $\lambda$. This proves nonscalarity. Use A25.1 ⟨1⟩1 with $L=-sQ$ for the derivative.

**⟨1⟩QED.** Strict convexity and ⟨1⟩2–3 give the threshold. In bare insertion each boundary touches a new cup fixed throughout the image. Its expectation in $\sigma$ is exactly $\lambda$. Thus the minimum is uniquely at zero, even in the equality case of (4). For the stated scaling apply [A17 §4](detail-energy.md).

**Implication.** Freezing is selected by this projection of the coarse state onto the interaction family. The obstruction holds for any choice of the preceding Hamiltonian. This is a reason to require sector survival and a response test during the search and to vary the refinement as well as the interaction.

## Diagnostics

On two to four half-$E_8$ cells at $\beta=a=1$ the threshold (4) is about $0.252898$. With coarse $g=1$ the fitted fine coupling in $[0,2]$ is zero for bare insertion, about $0.962664$ at angle $0.55$ and $1.030894$ with the two layers $0.25,0.4$ of [A18](annulus-spread.md). Run the [finite calculation](../scripts/annulus_search.py) with

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m scripts.annulus_search --couplings 1 --layers 0 --layers .55 --layers .25 .4 --fit
~~~

The [checks](../tests/test_annulus_search.py) compare the threshold to the cell matrix and the objective to dense exponentials. At low temperature the gap between the threshold and $\lambda$ can be below floating-point resolution. The conclusion about bare insertion comes from §3.
