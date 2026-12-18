# Can the cubic term in the current bracket depend on the state?

*18 December 2026. R43, after an argument of the GPT-6.3 Astra prover. The GPT-6.3 Astra coordinator used a single modulated profile for the spatial bound. [Review record](reviews/scalar-cubic.md).*

**Question.** Without a wave law, the current and energy bracket has degree at most three. Is its leading coefficient already a number?

**Idea.** Translate the Fourier profile of a fixed test function far up in frequency. The fourth-order term in the double commutator is positive in the limit. The finite-range lattice bound on that coefficient is uniform in the input energy, even though bounds on the lower coefficients are not. This makes its local density a bounded point field.

## 1. A local bound

**Inputs.** Take [R42 §§1–2](current-bracket.md), including the uniform cups, buffered crossings and the neutral vacuum component $G_1$, with finite energy span $\mathcal V$. In the notation of R42 set
$$
     L_l=-[m^3]\,b_l(m),\qquad L(g)=\sum_l\widehat g_l L_l .
$$
Here $[m^3]$ extracts a coefficient. These are forms initially. The series converges on each pair of finite inputs for a smooth spatial test $g$ by interpolation at $m=0,1,2,3$ and R42.1 (1). Use normalised length on the circle.

**Output R43.1.** There is $C$ depending only on the local interaction and the time unit such that
$$
              0\le L(|f|^2)\le C\|f\|_2^2 1                            \tag{1}
$$
for every smooth $f$. Each $L(g)$ extends to a bounded operator of norm at most $4C\|g\|_1$ and commutes with the neutral measurements on arcs separated from its support.

**⟨1⟩1.** Let $f=\sum_j f_j e_j$ be a trigonometric polynomial, $\xi\in\mathcal V$ a unit vector, and put $A_r=\sum_j f_j E_{r+j}$ for integer $r$. Then
$$
  \lim_{r\to\pm\infty} r^{-4}
             \langle\xi,[A_r^*,[H,A_r]]\xi\rangle
                       =\langle \xi,L(|f|^2)\xi\rangle\ge0.             \tag{2}
$$

> **⟨2⟩1.** The expression before division is the pairing of the form
> $$
>                        -\sum_{i,j}\bar f_i f_j(r+j)b_{j-i}(r+j).
> $$
>
> **Proof.** Use R42.1 (2), then (3) of R42.2. The inner commutator takes values in the negative half scale, paired with energy outputs in the positive half scale. Polynomiality gives the claimed leading coefficient.
>
> **⟨2⟩2.** On expanding the double commutator, the terms with $H$ on an input are $O_{\xi,f}((1+|r|)^3)$.
>
> **Proof.** By [R38.2 (2)](cup-energy-inequality.md), $\|E_m\eta\|_{-1/2}\le C_\eta(1+|m|)$ for a fixed finite input, passing to finite output lists in the ordered comparisons and then the full sum. Aliases do not occur eventually at any fixed index. R42.1 (1) gives the complementary bound with exponent two in the positive half scale. Cauchy–Schwarz gives $\|E_m\eta\|\le C'_\eta(1+|m|)^{3/2}$. Apply this to $\eta=\xi,H\xi$ and both finite lists of modes.
>
> **⟨2⟩QED.** The other two terms are $\|H^{1/2}A_r\xi\|^2+\|H^{1/2}A_r^*\xi\|^2$. They are nonnegative. Divide by $r^4$ and apply the two substeps, also proving reality in (2).

**⟨1⟩2.** Use the finite versions $A_{r,N}$ with the same coefficients and the ordered comparison $\xi_N$ for $\xi$. Write
$$
   C_N(r)=\tfrac12\sum_{s=\pm1}\operatorname{Re}
       \langle\xi_N,[A_{sr,N}^*,[H_N,A_{sr,N}]]\xi_N\rangle,\qquad
                  X_N(r)=N^2\sin^2(\pi r/N)/\pi^2 .
$$
For all sufficiently large $N$ this is a quadratic polynomial in $X_N(r)$ with leading coefficient bounded in absolute value by $C\|f\|_2^2$, independent of $\xi$.

> **⟨2⟩1.** The dependence on $r$ is through $1,\cos(2\pi r/N),\cos(4\pi r/N)$.
>
> **Proof.** Scalar subtractions disappear. Apart from them $A_{r,N}=\lambda N\sum_j f(j/N)e^{2\pi irj/N} h_j$ in [R32](cup-mode-bound.md) notation. The two outer density indices in $[h_i,[h_k,h_j]]$ differ by at most two cyclically for a nonzero term, as in [R40.1 step 1](current-moments.md). Indeed $k$ must be within one of $j$, and $i$ within one of $k$ or $j$. Sum the two signs.
>
> **⟨2⟩QED.** Before substitution the coefficients have absolute values at most
> $$
>       C N^3\sum_j\sum_{|k|\le2}|f(j/N) f((j+k)/N)|
>                  \le C' N^4\|f\|_2^2 .
> $$
> Use the bounded local norms, bounded number of middle indices, $\|\xi_N\|\le1$, Cauchy–Schwarz and discrete orthogonality once $N$ exceeds the frequency span of $f$. Substituting $\cos(2\pi r/N)=1-2\pi^2 X_N(r)/N^2$ supplies $N^{-4}$ in the quadratic coefficient.

**⟨1⟩3.** Equation (1) holds.

> **⟨2⟩1.** All three coefficients of step 2 are bounded for fixed $f,\xi$.
>
> **Proof.** At $r=0,1,2$ the two middle terms in the expansion are bounded by R32.2 (3), and the input terms by that estimate for $\xi_N,H_N\xi_N$, which lie in a fixed band. The nodes tend to $0,1,4$, so interpolate.
>
> **⟨2⟩2.** On a subsequence where the coefficients converge, the limit polynomial $p$ satisfies
> $$
>       \tfrac12\sum_{s=\pm1}\operatorname{Re}
>          \langle\xi,[A_{sr}^*,[H,A_{sr}]]\xi\rangle \le p(r^2)
> $$
> for every fixed integer $r$.
>
> **Proof.** At fixed indices the energies converge on these inputs in full norm by R32.2 and [R33.1 step 2](cup-wave.md). This also holds with input $H_N\xi_N$ by the convergence of its finite coordinate list. Hence the input terms converge. For the two positive middle terms restrict to finite ordered output lists and then increase those lists. This gives the lower semicontinuity inequality, allowing a tail.
>
> **⟨2⟩QED.** Divide by $r^4$ and send $r$ to infinity after the size limit. Apply steps 1–2. The resulting bounds on all unit vectors give (1) by polarisation. Extend to smooth $f$ by Fourier approximation in the smooth topology and the initial form bounds.

**⟨1⟩4.** For smooth $g$, $L(g)$ is bounded as stated.

**Proof.** For real nonnegative $g$ apply (1) to $\sqrt{g+\epsilon}$ and let $\epsilon\downarrow0$. For real $g$ bound it above and below by $\pm\sqrt{g^2+\epsilon^2}$ and use positivity just proved. Take the limit for the scalar integrals, giving $|\langle\xi,L(g)\xi\rangle|\le C\|g\|_1\|\xi\|^2$. Split a complex $g$ into its two real parts and polarise to get the claimed bound.

**⟨1⟩QED.** If $g$ is compactly supported inside an arc $I$, take smooth $\eta=1$ near its support with clearance inside $I$. The third forward difference at $j=0$ of $B(\eta e_j,g e_{-j})$ in R42.2 is $-6L(g)$. Indeed at fixed pair of Fourier indices $u,v$ it takes the third difference of $b_{u+v}(u+j)$, giving $-6 L_{u+v}$, and $\eta g=g$. Sum by rapid decay. Use step 4 and R42.2 for commutation. For a test with support separated from an arc choose such an $I$ in the remaining gap, or partition the test into smaller pieces.

## 2. The leading coefficient

**Inputs.** Use §1 with [A82.1](line-arrows.md) and the spatial action of [A74.3](charged-angles.md). Use $M(m^2)=Am^2+Bm^4$ for the vacuum moment of [R39.1](three-harmonics.md).

**Output R43.2.** On the neutral vacuum component
$$
        L_l=2B\delta_{l0}1,\qquad
          b_l(m)=[P_0,E_l]+m D_l-2B\delta_{l0}m^3 1                    \tag{3}
$$
for forms $D_l$. This does not assume either vacuum test.

**⟨1⟩1.** Let $g_j$ be a smooth nonnegative approximate identity of integral one supported in shrinking intervals about a point in the cut chart of A82. Every weak operator cluster point of $L(g_j)$ is scalar.

**Proof.** R43.1 gives uniform boundedness. For any testing arc whose closure avoids the point, all sufficiently late terms commute with its algebra. Pass to the weak operator limit and apply A82.1 at $p=1$. Cluster points exist by diagonal extraction on the separable space.

**⟨1⟩2.** $L_l$ is zero for $l\ne0$, and $L_0$ is scalar.

**Proof.** Conjugating $E_m,P_m$ by spatial rotations in turns multiplies each by $e^{-2\pi ims}$ at displacement $s$, by the finite shift computation of [A2](annulus-lattice.md) on the implementing subsequence in A74.3. Pass to the energy outputs and to the forms via R42.1 (2), using energy commutation for the shifts and the conserved zero mode. Thus $b_l$ and $L_l$ have the character at $l$. Simultaneous eigenvectors of energy and the spatial action span $\mathcal V$. For each pair at most one $L_l$ has a nonzero entry. In the limit of step 1 its multiplier $\widehat g_j(l)$ tends to a phase of modulus one. For $l\ne0$ the two eigenvectors have different characters and are orthogonal. Their entry must vanish. For $l=0$ the multiplier is one, giving the same scalar matrix as the cluster point on every character space. Use the boundedness of each coefficient from §1.

**⟨1⟩3.** The scalar is $2B$.

**Proof.** The vacuum expectation of $[E_{-m},[H,E_m]]$ is $2M(m^2)$ by the two output moments and $H\Omega=0$. It is also $-m$ times the vacuum expectation of $b_0(m)$. Compare leading coefficients.

**⟨1⟩QED.** Apply R42.2 (4). In $m b_l(m)-(l-m)b_l(l-m)$ a cubic coefficient of $b_l$ contributes $4l$ times itself to the coefficient of $m^3$, hence zero by steps 2–3. The quadratic coefficient contributes twice itself and the right side is affine. Thus $b_l$ has no quadratic term. Its value at zero is $[P_0,E_l]$, giving (3).

**Scope.** The scalar describes the bracket on the physical component. The upper comparison in §1 leaves room for the lost quartic moment of R40. The remaining forms in (3) have not been identified with the stress tensor.
