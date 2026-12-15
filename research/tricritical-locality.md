# What does locality mean when the number of sites in a gate grows?

*15 December 2026. T6. Proof by GPT-6.3 Astra, checked independently by Sol. See the [review](reviews/tricritical-locality.md).*

**Question.** Does a range $O(\log n)$ on a ring of $n$ cells give a local continuum theory? Can one test causal propagation directly with finite lattice commutators?

**Answer in brief.** The angular range goes to zero. Summing the wavelet collars also gives a vanishing tail. For the Hamiltonian and observables of [T5](tricritical-oar.md) there is a stronger statement. At spacelike separation, dynamical commutators tend to zero in operator norm on inputs of bounded rescaled energy, and in trace norm after a single positive heat factor. The dynamical conclusion uses the limiting Virasoro net and the spectral estimates.

## 1. Three support statements

Use the full neutral Fibonacci rings of [T4](tricritical-fib.md) or [T4′](tricritical-short.md), the doublings, Hilbert embeddings $J_n\colon\mathscr K_n\to\mathcal K$, physical isometry $W$ and ground-subtracted generator $\widetilde K_n$ of T5. Write $D_0$ for the limiting physical generator $D_{\rm phys}$ and $P=WW^*$. Distances are geodesic angular distances on a circle of circumference $2\pi$. Time is in the units of $D_0$.

1. *Hamiltonian density.* At finite size every local summand is supported on at most $4R_n+1$ cells, up to rounding slot boundaries, where $R_n$ is the least odd integer at least $4096\log n$. For the stress representatives use radius $6R_n+2$. Multiplying by the spacing $2\pi/n$ shows that the diameters go to zero. No term touches two prescribed compact arcs at strictly positive distance once $n$ is sufficiently large.
2. *Observable maps.* A stage-$n$ arc lifts through any number of further steps with enlargement at most
$$C\sum_{j\ge0}\frac{(\log n+j\log2)^2}{2^j n}
=O\left(\frac{(\log n)^2}{n}\right)$$
on either side, by T5 §3. Therefore operators from sufficiently fine stages supported on two such arcs have commuting images at every common later stage. For a fixed starting stage the bound is a collar determined by that stage.
3. *Physical propagation.* Under T5 the local net on $P\mathcal K$, read through $W$, is $\mathcal B(I)=\mathcal A_{\rm Vir,7/10}(-I)\,\bar\otimes\,\mathcal A_{\rm Vir,7/10}(I)$. Evolving by $U(s)=e^{isD_0}$ translates the two chiral test intervals by $s$ in their respective coordinates. In spatial coordinates the two supports are $I-s$ and $I+s$. Thus for $A\in\mathcal B(I)$ and $B\in\mathcal B(J)$,
$$[U(s)A U(-s),B]=0\qquad (|s|<\operatorname{dist}(I,J)).$$
This uses chiral locality. Neither of the first two geometric estimates alone controls the propagation velocity.

On the physical finite-energy core the constant smearings of the local stress representatives give the same total energy as the full Hamiltonian in the limit. In fact (6) of T4 and [T3](tricritical-stress.md) give
$$\big\|(\widetilde K_n-A_n(1,1))T_n^{\rm Fib}\xi\big\|\to0,$$
since the ground shift tends to zero and the two stress zero modes sum to $D_0$ there. This is a core estimate for the sum. It need not hold for arbitrary partial sums of the bare energy density.

## 2. A finite-energy commutator test

Let $A_n,B_n$ be uniformly bounded operators on the finite rings with supports inside fixed compact subarcs of $I,J$ for large $n$. Suppose they and their adjoints converge on physical labels as in T5 §1, to $A,B$ respectively. Define
$$C_n(s)=[e^{is\widetilde K_n}A_n e^{-is\widetilde K_n},B_n].$$

**T6.** For $0\le T<\operatorname{dist}(I,J)$, every finite $E\ge0$ and every $\beta>0$,
$$
\sup_{|s|\le T}\|C_n(s)\mathbf1_{[0,E]}(\widetilde K_n)\|\to0,\qquad
\sup_{|s|\le T}\|C_n(s)e^{-\beta\widetilde K_n}\|_1\to0.
$$
One may use the left heat factor or left energy projection instead. The hypotheses admit representatives of every $A\in\mathcal B(I_0)$ and $B\in\mathcal B(J_0)$ when $\overline{I_0}\subset I$ and $\overline{J_0}\subset J$.

*Proof.* Take norm-preserving natural-family arc lifts of $A_n$ as in T5 §4. Their represented operators agree with $J_n A_nJ_n^*$ on the stage range. The shrinking collars place these represented lifts in $\mathcal M(I)$ eventually. Any weak cluster point restricts to $A$ on the physical space and reduces it by the same intertwining argument as in T5 §4. Hence $A\in\mathcal B(I)$ and similarly for $B$. The operators $J_n A_nJ_n^*$ and their adjoints converge on $W\mathcal H_{\rm phys}$ to $WAW^*$ and its adjoint, and likewise for $B_n$. By T5 §3 the same holds for the time evolutions uniformly on each compact time interval. Products have the corresponding convergence on this subspace. Indeed replace the factors from right to left, using the uniform norm bounds and the fact that continuous images of a compact time interval on a fixed vector are compact. All limiting factors preserve the physical subspace. Since $J_n^*J_n=1$, the product is the embedding of the lattice product. By §1 we have
$$\sup_{|s|\le T}\|J_n C_n(s)J_n^* W\xi\|\to0\qquad(\xi\in\mathcal H_{\rm phys}).$$

By T5 (2), $J_ne^{-\beta\widetilde K_n}J_n^*$ converges in trace norm to $We^{-\beta D_0}W^*$. Replace the heat in the embedded commutator product by this limit using the uniform commutator bound $2\sup_n\|A_n\|\sup_n\|B_n\|$. A finite spectral sum for the limiting heat costs arbitrarily little in trace norm. The commutator times each of its rank-one terms tends to zero in trace norm uniformly by the preceding display. This proves the heat claim. Right multiplication by $e^{\beta\widetilde K_n}\mathbf1_{[0,E]}(\widetilde K_n)$ costs at most $e^{\beta E}$, giving the first claim even when $E$ equals a limiting energy. Taking adjoints proves the left versions.

For existence of representatives, T3 and T4 supply them for smooth stress exponentials, hence for finite algebraic combinations by the product argument. To approximate an arbitrary bounded operator in a smaller arc use the strong-star form of Kaplansky density in the algebra generated by these exponentials. On the separable physical space take a sequence of polynomials converging strongly with adjoints with norms bounded by a constant $b>0$. The lattice representatives of each polynomial are bounded uniformly in size, possibly with bounds depending on the polynomial. Clip each lattice representative $X$ to $X f(X^*X)$ with $f(t)=\min(1,b/\sqrt t)$ and $f(0)=1$. This preserves support, enforces the common bound $b$ and preserves the label limit and its adjoint by polynomial approximation on each fixed bounded spectrum interval. Choose increasing size thresholds for these polynomials by testing both the operators and their adjoints on a countable dense set of physical vectors. All supports eventually fit a fixed compact subarc containing the closure of the smaller arc. The diagonal sequence gives the claimed family. $\square$

## 3. Limits

This is a spacelike propagation result for convergent observables on bounded-energy inputs. It does not supply a uniform Lieb–Robinson bound on all states. Neither the number of sites in a density nor the unscaled coupling strengths are required to stay bounded. No control is claimed at the light cone or uniformly as $\beta\downarrow0$.
