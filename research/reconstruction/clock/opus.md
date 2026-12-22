# Can mobile, branching anyons at finite density replace the clock's exact coherence?

**PR119 · Proposal · 22 December 2026.** Independent proposal by Claude Opus 5.6. [PR123 §§1, 3 and 5](astra-opus-check.md#1-signed-verdict-on-cad-aae-and-b) give the reviewed scopes and qualifications. See the register for the scope of any reviewed result. [Guide and source provenance](README.md) · [Claim register](../../README.md)

## 0. Verdict

**The strong statement is not proved here, and its literal reading is false.**

1. *PR0 is not proved.* I have no interaction, for a general unitary fusion category, for which all four PR1 conditions are established. §8 states exactly what is missing.
2. *The literal implication is false in every nontrivial category.* Theorem D gives, for each nontrivial $\mathcal C$, a nonempty open set of fixed range-two interactions that have a uniformly positive density of hopping, pair conversion and (when it exists) branching, a simple joint unit ground at each size $N\ge3$, and the energy bound (II), and that still fail PR1. This remains true when about half of the strands or more carry nonunit charge and the dominant term adds all split and fuse histories in phase.
3. *The canonical form of the mechanism is decided, except at one point.* Take any object $X$ such that $X\bar X$ generates $\mathcal C$, use the site $X\bar X$, and set coherent splitting and fusion against $x\ge0$ times the vacancy reward of the same algebra. This is an explicit finite rule for every input. At the balanced weight $x=1$ and $d_X<2$ it reaches the conclusions of PR1 on joint subsequences. This is the recorded result R63 under its inputs, read as a mobile chain. The rule fails for every $x\ne1$, and for $d_X>2$ it fails at $x=1$ too, in every category (Theorem E). Only $d_X=2$, $x=1$ is left open. For the Haagerup category $\mathcal H_3$ the rule fails for every $X$ and every $x$.
4. *Exact coherence in time cannot survive in a critical limit.* Theorem A shows that a chain passing PR1 tests 1 and 2 has no decomposition of its energy into positive pieces that each ignore a fixed arc, even with an error tending to zero in scaled units. The clock's sums of squares $\|v-Du\|^2$ with a common zero are of this kind.

**What is proved for every nontrivial $\mathcal C$, arbitrary associator and multiplicities.**

| | Statement | Uses |
|---|---|---|
| **A** | No coherent critical chain. The positivity defect of any local splitting is bounded below in scaled units. For the density itself there is an explicit constant in $v$ and $c_++c_-$. Under reflection the defect is of order exactly one, and $c_++c_-\le12\pi^2\lVert A\rVert/v$. | PR1, PR2, PR4, L83, PR10, PR34 |
| **B** | A quantitative test that fusion matters. A passing reflected chain is at distance at least $\sigma^2/8C$ per cell from every inert spectator Hamiltonian of ground entropy $\sigma$ per cell, after any unitary change of variables. | PR10 T-C |
| **C** | For an open dense set of *all* chains under (R), the joint ground is nondegenerate and lies in the unit puncture at every finite size, and every excitation energy is a sum of two squares at two cuts. An explicit finite rule gives a site and a cone of one-strand-periodic interactions. On its strict part, local probabilities are bounded below uniformly in the size, with explicit constants. On the whole cone (II) holds and PR1 is equivalent to four tests on the unit ring. | A1, A2, A24, PR10, PR20, PR68, PR81, PR103 |
| **D** | For every simple algebra $A$ in the strand, the energy that puts all split and fuse histories of $A$ in phase lies in the cone, has exact refinement maps and is massive. An open set of strict chains around it fails PR1. | A1, A47, A52, PR10, PR66 |
| **E** | The canonical rule with vacancy weight $x\ge0$ fails for every noninvertible object $X$ unless $x=1$ and $d_X\le2$. For $x\ne1$ some charged heat trace stays comparable to the vacuum one at all temperatures. For $x=1$ and $d_X>2$ two unit levels approach each other exponentially fast. | A44, A47, A93, PR22–PR24, D, two external theorems on random-cluster models |

**Route.** The clock keeps coherence along time, as a sum of local squares with a common zero. Theorem A closes that route. Theorem C moves the coherence to the space direction, where a turned bond $Q=1+WW^*$ adds the amplitudes of *particle on the left*, *particle on the right* and *split pair*. Reflection positivity then supplies a substitute for the common zero whose defect stays bounded. Theorems D and E measure how far this mechanism goes. Perfect interference of the split and fuse histories gives a massive condensate. Set against the vacancy reward, it is critical at the balanced weight below index four. No other weight works, and above index four two vacua coexist at the balance. So in general a tuning is needed that leaves the algebra of the two cup patterns, and no property valid on the whole cone can supply it.

**Exact remaining gap.** Find, from finite data, a point of the closed cone of §4 at which the four unit-ring tests (U), (S) or (H), (O) and (V) of PR68 hold uniformly in the ring size. The gap concerns every input outside the passing classes already recorded in the register, for instance $\mathcal H_3$, where the point must also lie off the line of Theorem E. The estimates I have are strict at fixed size, local, or one-sided.

## 1. Conventions and imported results

$\mathcal C$ is a nontrivial unitary fusion category in the conventions of [A1 §1](../../annulus-lattice.md), $\mathcal D=\sum_ad_a^2>1$, $F:Z(\mathcal C)\to\mathcal C$ is the forgetful functor, and $K_{p,n}=\operatorname{Hom}(Fp,Y^n)$, $K_n=\bigoplus_pK_{p,n}$. Traces on morphism spaces are categorical unless called ordinary, $\|x\|_2^2=\operatorname{Tr}(x^*x)$, and $\operatorname{ptr}^L$ is the unnormalised left partial trace. All energies are in the $D_n$ units of [PR1 §1](../principle.md).

**Imported, reviewed in the register, used only as stated there.**

| ID | What is used |
|---|---|
| A1, A2 | Bends, seams, locality and rotation on $K_{p,n}$, for any word interaction |
| A24.1, PR20.1 ⟨1⟩4 ⟨2⟩1 | The rightward turn $S$ on $\operatorname{End}(u^2)$, $S(1)=rr^*$, $S(rr^*)=1$, $S(T)^*=S^{-1}(T^*)$, $S^2(T)=T^\vee$ |
| L83.2 | The speed estimate for finite-range interactions, with the exponential rate in its step ⟨1⟩2 |
| PR1 §2, ⟨1⟩1 and §3 (7) | Common extraction under tests 1 and 2, and the damped formula for $c_\sigma$ |
| PR2 V4 (4), V5 | Neutral words in any open arc create a dense set of the unit space from the vacuum. That space is infinite-dimensional when a nonunit label is present |
| PR4 Q1, Q4 | $E_{\mp2}\Omega/v$ is the vector $L^{\pm}_{-2}\Omega$ of squared norm $c_\pm/2$ and energy $2v$ |
| PR10 T-A, T-B, T-C | Reflection hypothesis (R), unit top, inequality (2), heat growth $\exp(C/s)$ |
| PR34.1, PR34.2 ⟨1⟩3 | The static bound (2) there, and convergence of the reduced response under PR1 |
| A47, A52.1 | Traces of cup words on the torus for any arrow of dimension above one, and the matrix $C$ of the quarter turn |
| PR24.1, PR24.2 ⟨1⟩1–2 and QED | Loop weights at loop value above two, puncture traces and the count of levels, used in §6 |
| A32.1 ⟨1⟩2, A40.2 ⟨1⟩1 | Comparison of boundary conditions and the mesh limit for the quantum random-cluster model, used in E(c). Neither step uses that the cluster weight is an integer |
| A44.1, A44.2 ⟨1⟩1, A93.2 | Crossings of buffered boxes at the balanced point for loop value in $(1,2]$, and their composition, used in E(c) |
| PR56.1 ⟨1⟩2 | Comparison of turned unit traces at two even sizes, used in §9 |
| PR66.1–3 | The finite certificate of a massive band, the condition of twist one, openness and the statement about paths |
| PR68.1 | Under (R), PR1 is equivalent to (U), (S) or (H), (O), (V) |
| PR81.2 step 1, PR103.1 ⟨1⟩1–2 and QED, PR103.2 ⟨1⟩1–3 | The half-ring form of the ring sum and the two-square identity. These parts use $T=T^*=T^\vee$, $S(T)\ge0$ and strict positivity of the ground matrix, and not the other two tests of PR103 |
| PR103.3 ⟨1⟩1 and ⟨1⟩4 ⟨2⟩2 | Replacement of a charged vector by a positive matrix, and one trace inequality |
| R63, PR1 §5, H13, PR95.5, PR70 | The solved cup chains, the algebra on $1\oplus x$, the solved $\mathrm{Vec}_{\mathbb Z_2}$ stencil, and the reach of the recorded closure moves. Used only for context in §§6, 8 and 10 |

**Notation for the turn.** $u$ is a strand that is symmetrically self-dual with one standard cup $r:1\to uu$ for both zigzags, $D=r^*r=d_u$, $e=rr^*/D$. Explicitly
$$
S(T)=(1_{uu}\otimes r^*)(1_u\otimes T\otimes1_u)(r\otimes1_{uu}),\qquad
S^{-1}(Q)=(r^*\otimes1_{uu})(1_u\otimes Q\otimes1_u)(1_{uu}\otimes r).
$$
For $k\in\operatorname{End}(u)$ the zigzags give
$$
S(1_u\otimes k)=r\,\big((k^*\otimes1_u)r\big)^*,\qquad
S(k\otimes1_u)=\big((1_u\otimes k)r\big)\,r^* .                         \tag{1}
$$
$S$ preserves the norm $\|\cdot\|_2$, since it is a composition of bends.

## 2. Theorem A. A critical chain is never exactly coherent

In the clock studies [L7](../../README.md), L14 and L90–93 the energy is a sum of local squares $\|v-Du\|^2$ with one exact common zero. The question of this section is how much of that structure a passing chain can keep.

**Inputs.** $h\in\operatorname{End}(Y^k)$ is a fixed Hermitian word that passes the first two PR1 conditions, *spectral control* and *local preparation* (I), on an unbounded schedule. Work on the unit ring $K_{1,n}$, and write $D_n$ for its restriction there, $\Omega_n$ for the ground and $\tau_{n,t}(X)=e^{itD_n}Xe^{-itD_n}$. For an open arc $J$ let $\mathcal A_n(J)$ be the algebra of words on the cells inside $J$ and $\mathcal A_n(J)'$ its commutant in $B(K_{1,n})$. Fix nonempty open arcs $J_1,\ldots,J_r$ with complements of positive length.

**Output A(a), proposed.** There are $\epsilon_0>0$ and $n_0$, depending on $h$ and the arcs, such that for no scheduled $n\ge n_0$ do operators $Q_1,\ldots,Q_r$ on $K_{1,n}$ exist with
$$
0\le Q_i\in\mathcal A_n(J_i)',\qquad D_n\le\sum_{i=1}^rQ_i\le D_n+\epsilon_0 1 .              \tag{2}
$$

**⟨1⟩1.** It suffices to contradict the following. **Assume** scheduled sizes tending to infinity, numbers $\epsilon_n\to0$ and operators $Q_i=Q_{i,n}$ that satisfy (2) with $\epsilon_n$ in place of $\epsilon_0$.

**Proof.** If A(a) fails, then for every integer $j$ (2) can be solved with $\epsilon_0=1/j$ at some scheduled $n_j\ge j$.

**⟨1⟩2.** On a further subsequence there is an ordered comparison of $K_{1,n}$ with a Hilbert space $H_1$ carrying $H\ge0$ with simple zero $\Omega$. The ordered eigenvalues of $D_n$ converge to those of $H$. There is a least positive eigenvalue $E_1\in[g,\infty)$ of $H$ with unit eigenvector $\psi_1=\lim\psi_{1,n}$, where $D_n\psi_{1,n}=E_{1,n}\psi_{1,n}$ and $E_{1,n}\to E_1$.

**Proof.** PR1 §2 ⟨1⟩1 gives the extraction, a simple ground and infinite-dimensional physical spaces, by V5 for a nontrivial centre and by its step 3 for a trivial one. The heat bound makes the spectrum discrete. The gap $g$ passes to the limit.

**⟨1⟩3.** *Local time averages.* Fix $i$ and open arcs $O_i\Subset U_i\Subset J_i$ with distance $\ell_i>0$ from $O_i$ to the complement of $U_i$. Let $A_n\in\mathcal A_n(O_i)$, $\|A_n\|\le a$, and $\phi\in C_c^\infty(-T,T)$ with $4\mathrm e\,k(2k-1)\|h\|\,T\le\ell_i$. Put
$$
\widehat B_n=\int\phi(t)\,\tau_{n,t}(A_n)\,dt,\qquad B_n=\int\phi(t)\,\tau^{U_i}_{n,t}(A_n)\,dt ,
$$
where $\tau^{U_i}_{n,t}$ uses only the terms of $D_n$ supported in $U_i$. Then $B_n\in\mathcal A_n(J_i)$, $\|B_n\|\le a\|\phi\|_1$ and
$$
\|\widehat B_n-B_n\|\le 2\mathrm e\,\|h\|\,T\,\|\phi\|_1\,a\,n^2\,e^{-\ell_in/(2k)} .                         \tag{3}
$$

**Proof.** Apply [L83.2](../../local-time-limit.md) with mesh $1/n$, support radius $k$, strength $\|h\|$ and overlap count $2k-1$. Its step ⟨1⟩2 bounds the norm of each omitted commutator, per unit norm of the term, by $2\exp(1-\ell_in/k+2\mathrm e(2k-1)\|h\||t|n)\le2\mathrm e\,e^{-\ell_in/(2k)}$ for $|t|\le T$. Its QED sums at most $n$ omitted terms of norm at most $n\|h\|$ over a time at most $T$.

**⟨1⟩4.** With $\widetilde\phi(E)=\int\phi(t)e^{itE}dt$ one has $\widehat B_n\Omega_n=\widetilde\phi(D_n)A_n\Omega_n$. If the sequence $A_n$ implements $A$ in the sense of V4, then in the comparison $\widehat B_n\Omega_n\to\widetilde\phi(H)A\Omega$ and $D_n\widehat B_n\Omega_n\to H\widetilde\phi(H)A\Omega$.

**Proof.** $D_n\Omega_n=0$ gives the formula. $\widetilde\phi$ and $E\widetilde\phi(E)=i\int\phi'(t)e^{itE}dt$ are bounded and continuous, and $A_n\Omega_n\to A\Omega$ in norm. Apply the two functions in the ordered eigenbases and use dominated convergence.

**⟨1⟩5.** Let $\mathcal S_i$ be the linear span of the vectors $\widetilde\phi(H)A\Omega$, with $\phi$ as in ⟨1⟩3 and $A$ implemented by neutral words in $O_i$. Then $\mathcal S_i$ is dense in $\operatorname{Dom}(H)$ for the graph norm $(\|\xi\|^2+\|H\xi\|^2)^{1/2}$.

> **⟨2⟩1.** **Suppose** $\chi\in\operatorname{Dom}(H)$ is graph-orthogonal to $\mathcal S_i$. For $A$ as above put $F(t)=\langle\chi,e^{itH}A\Omega\rangle$. Then $\int(\phi-\phi'')F\,dt=0$ for every $\phi\in C_c^\infty(-T,T)$.
>
> **Proof.** $\widetilde\phi(H)A\Omega\in\operatorname{Dom}(H^2)$ and $E^2\widetilde\phi(E)=-\widetilde{\phi''}(E)$. The graph inner product is therefore $\langle\chi,(1+H^2)\widetilde\phi(H)A\Omega\rangle=\int(\phi-\phi'')F\,dt$.
>
> **⟨2⟩2.** $F=0$ on $\mathbb R$.
>
> **Proof.** By ⟨2⟩1, $F''=F$ as a distribution on $(-T,T)$, so $F(t)=ae^t+be^{-t}$ there. As $H\ge0$, $F$ extends to a bounded continuous function on the closed upper half-plane that is analytic inside. The difference $F(z)-ae^z-be^{-z}$ vanishes on a real interval, hence on the closed half-plane by reflection. So the formula holds on $\mathbb R$, and boundedness gives $a=b=0$.
>
> **⟨2⟩QED.** $\langle\chi,A\Omega\rangle=F(0)=0$ for every such $A$. By V4 (4) with $p=1$ on the arc $O_i$ these vectors are dense in $H_1$, so $\chi=0$.

**⟨1⟩6.** For each $i$, $\langle\psi_{1,n},Q_i\psi_{1,n}\rangle\to0$.

> **⟨2⟩1.** Let $\widehat B_n,B_n$ now denote one fixed finite sum of terms as in ⟨1⟩3, and $\chi_n=\psi_{1,n}-\widehat B_n\Omega_n$. Then
> $$
> \|Q_i^{1/2}\psi_{1,n}\|\le\langle\chi_n,(D_n+\epsilon_n)\chi_n\rangle^{1/2}
>  +(2n^2\|h\|+\epsilon_n)^{1/2}\|\widehat B_n-B_n\|+\|B_n\|\,\epsilon_n^{1/2} .
> $$
>
> **Proof.** Write $\psi_{1,n}=\chi_n+(\widehat B_n-B_n)\Omega_n+B_n\Omega_n$. All the $Q$'s are nonnegative, so $Q_i\le D_n+\epsilon_n$. This gives the first term, and the second with $\|D_n\|\le2n^2\|h\|$. For the third, $B_n\in\mathcal A_n(J_i)$ commutes with $Q_i^{1/2}$ and $\langle\Omega_n,Q_i\Omega_n\rangle\le\epsilon_n$.
>
> **⟨2⟩QED.** Let $\eta>0$. By ⟨1⟩5 choose the finite sum with $\|\chi\|^2+\|H\chi\|^2\le\eta^2$ for $\chi=\psi_1-\lim\widehat B_n\Omega_n$. Hold it fixed and let $n\to\infty$. The second term vanishes by (3), and the third since $\|B_n\|$ stays bounded. By ⟨1⟩4, $\limsup\langle\chi_n,D_n\chi_n\rangle\le\frac12\lim(\|\chi_n\|^2+\|D_n\chi_n\|^2)\le\eta^2/2$. Now let $\eta\to0$.

**⟨1⟩QED.** The left inequality of (2) gives $\sum_i\langle\psi_{1,n},Q_i\psi_{1,n}\rangle\ge E_{1,n}\to E_1\ge g>0$. This contradicts ⟨1⟩6, and ⟨1⟩1 finishes the proof.

**Output A(b), proposed. Every local splitting has a defect.** For $0<\delta<1$ there are $\epsilon_\delta>0$ and $n_\delta$ such that, for scheduled $n\ge n_\delta$, every identity $S_n-e_n=\sum_aq_a$ on $K_{1,n}$ with Hermitian $q_a\in\mathcal A_n(I_a)$ on arcs of length $|I_a|\le1-\delta$ satisfies
$$
n\sum_a\max\bigl(0,-\min\operatorname{spec}q_a\bigr)\ \ge\ \epsilon_\delta .                            \tag{4}
$$

**⟨1⟩1.** Put $r=\lceil2/\delta\rceil$ and let $J_i$ be the open middle half of $[i/r,(i+1)/r]$, $0\le i<r$. For each $a$ some $J_i$ is disjoint from $I_a$.

**Proof.** The complement of $I_a$ is an arc of length at least $\delta\ge2/r$. Such an arc contains a full grid interval.

**⟨1⟩QED.** Write $m_a=\max(0,-\min\operatorname{spec}q_a)$. Assign to each $a$ one index $i(a)$ from ⟨1⟩1 and put $Q_i=n\sum_{i(a)=i}(q_a+m_a)$. Then $Q_i\ge0$. Words on disjoint arcs commute, by item 1 of the register result A2, so $Q_i\in\mathcal A_n(J_i)'$. The sum is $D_n+n\sum_am_a$. Take $\epsilon_\delta=\epsilon_0(J_0,\ldots,J_{r-1})$ and $n_\delta=n_0$ from A(a).

**Consequence for the clock.** Suppose $S_n-e_n=\sum_aG_a^*G_a+\sum_ax_a$ on $K_{1,n}$ with $G_a$, $x_a$ local on arcs of length at most $1-\delta$, $x_a$ Hermitian and $n\sum_a\|x_a\|\to0$. Then tests 1 and 2 cannot both hold. The arcs may grow in proportion to $n$ and the $G_a$ may depend on $n$. In particular an energy of the form $\sum\|v-Du\|^2$ with an exact common zero is excluded for one fixed finite-range density.

**Output A(c), proposed. Under reflection the defect has order one.** Assume (R) and the setting of [PR10 T-B](../pressure.md), and $0<\delta<\frac12$. Take two closed arcs of length $\delta$ separated by two gaps of length $\frac12-\delta$, and open arcs $J_1,J_2$ compactly inside them. For all large even $n$ there are $Q_1,Q_2\ge0$ on the whole joint space $K_n$, commuting with the words on $J_1$ and on $J_2$ respectively, with
$$
D_n\le Q_1+Q_2\le D_n+\frac{\pi^2\|A\|}{2(1-2\delta)} .                                          \tag{5}
$$

**⟨1⟩1.** Let $\theta$ be the continuous function on the circle that equals $\pi/2$ on the first closed arc, $0$ on the second and is linear on the gaps. Put $t_j=\cos^2\theta(j/n)$, $s_j=\sin^2\theta(j/n)$ and
$$
Q_1=n\Big(\sum_jt_jh_j+\bar t\Lambda_n\Big)+\tfrac{\|A\|}2n\sum_j(\sqrt{t_j}-\sqrt{t_{j-1}})^2,
$$
and $Q_2$ likewise from $s$. Then $Q_1,Q_2\ge0$ on $K_n$.

**Proof.** This is PR10 (2) for the two profiles.

**⟨1⟩2.** $Q_1+Q_2=D_n+\frac{\|A\|}2n\sum_j|e^{i\theta(j/n)}-e^{i\theta((j-1)/n)}|^2$, and the last term is between $0$ and $\frac{\|A\|}2\int|\theta'|^2=\frac{\pi^2\|A\|}{2(1-2\delta)}$.

**Proof.** $t_j+s_j=1$ and $e_n=-\Lambda_n$. Since $0\le\theta\le\pi/2$, the square roots are $\cos\theta$ and $\sin\theta$. Use $|e^{ix}-e^{iy}|\le|x-y|$ and Cauchy–Schwarz on each step. The slope is $\pi/(1-2\delta)$ in modulus on a set of length $1-2\delta$.

**⟨1⟩QED.** $Q_1$ contains no $h_j$ with $\theta(j/n)=\pi/2$. As $h_j$ touches only cells $j$ and $j+1$, it commutes with words on $J_1$ for large $n$. The same holds for $Q_2$ and $J_2$. Steps 1–2 give (5).

For a reflected chain that passes tests 1 and 2, A(a) and A(c) bound the least possible defect for $J_1,J_2$ below and above by positive constants, uniformly in $n$. PR10 T-B is thus the positive replacement for the clock's common zero, and no better replacement of vanishing defect exists.

**Output A(d), proposed. An explicit constant for the density.** Let $h$ pass all four PR1 conditions, with speed $v$. Take the sizes along a common extraction of PR1, with ray charges $c_\pm$, and put $C=c_++c_-$. Let $w_{r,n}\ge0$ for $0\le r<\ell_n$ with $\sum_rw_{r,n}=1$ and $\ell_n=o(n)$, and put $\bar h_j=\sum_rw_{r,n}h_{j+r}$. If $\bar h_j\ge e_n/n-\eta_n$ on $K_{1,n}$ for every $j$, then
$$
\liminf_nn^2\eta_n\ \ge\ v\Big(\sqrt{1+C/8}-1\Big)>0 .                                          \tag{6}
$$

**⟨1⟩1.** Put $f(x)=1+\cos4\pi x$ and $X_n=n\sum_jf(j/n)(\bar h_j-e_n/n)$. For $n>2$, $X_n\ge-n^2\eta_n$ and $X_n=D_n+\frac12(\omega_nE_{2,n}+\overline{\omega_n}E_{-2,n})$ with $\omega_n\to1$.

**Proof.** $f\ge0$ and $\sum_jf(j/n)=n$. Exchanging the sums over $r$ and $j$ gives $\omega_n=\sum_rw_{r,n}e^{-4\pi\mathrm i r/n}$, and $r\le\ell_n=o(n)$.

**⟨1⟩2.** Put $w_n=(E_{2,n}+E_{-2,n})\Omega_n$ and $\xi_n=e^{-2aD_n}w_n/\|e^{-2aD_n}w_n\|$. For large $n$, $\langle\Omega_n,\xi_n\rangle=0=\langle\Omega_n,X_n\Omega_n\rangle$. Moreover $\langle\Omega_n,X_n\xi_n\rangle\to\frac v2\sqrt{C/2}$ and $\langle\xi_n,X_n\xi_n\rangle\to2v$.

**Proof.** By PR1 §3 ⟨1⟩4 and Q4 the vectors $e^{-aD_n}E_{\mp2,n}\Omega_n$ converge in norm on the extraction to $ve^{-2av}L^\pm_{-2}\Omega$. These have energy $2v$ and squared norm $v^2e^{-4av}c_\pm/2$, and they are orthogonal by momentum. Hence $\langle w_n,\xi_n\rangle=\|e^{-aD_n}w_n\|^2/\|e^{-2aD_n}w_n\|\to v\sqrt{C/2}$. The two contributions converge separately, so $\omega_n\to1$ does not change the limit. Since $D_ne^{-aD_n}$ is bounded, $\langle\xi_n,D_n\xi_n\rangle\to2v$. The modes $E_{\pm2,n}$ change the momentum by $\pm2$ modulo $n$. For $n>6$ they have no matrix element between the momenta $2$ and $-2$ of the two parts of $\xi_n$, nor a diagonal one on $\Omega_n$.

**⟨1⟩QED.** On the span of $\Omega_n,\xi_n$ the form of $X_n$ tends to $\begin{pmatrix}0&\frac v2\sqrt{C/2}\\ \frac v2\sqrt{C/2}&2v\end{pmatrix}$. Its lowest eigenvalue is $v-v\sqrt{1+C/8}$. Compare with ⟨1⟩1. $C>0$ by PR1.

For arbitrary splittings I prove only the unspecified constant $\epsilon_\delta$ in (4). A lattice divergence changes the density without changing $S_n$, and I do not control its second harmonic.

**Output A(e), proposed. A bound on the charges.** If a chain under (R) passes PR1, then on every common extraction
$$
c_++c_-\le\frac{12\pi^2\|A\|}{v} .                                                            \tag{7}
$$

**⟨1⟩1.** For fixed $m\ge2$, with $a_m(j)=\cos(2\pi mj/n)$ and the reduced inverse $R_n$ of $D_n$, $\limsup_n\|R_n^{1/2}E_n(a_m)\Omega_n\|^2\le\frac{\pi^2\|A\|m^2}4$.

**Proof.** PR34.1 gives the bound $\frac{\|A\|n}8\sum_j(a_m(j)-a_m(j-1))^2$, which tends to $\frac{\|A\|}8\cdot2\pi^2m^2$.

**⟨1⟩QED.** Put $C=c_++c_-$. By PR34.2 ⟨1⟩3 the vectors $R_nE_n(a_m)\Omega_n$ converge in norm to a vector of energy $vm$ and squared norm $\frac{C}{48}\frac{m^2-1}m$. The energy form is lower semicontinuous, so $\frac{vC(m^2-1)}{48}\le\frac{\pi^2\|A\|m^2}4$. The size limit is taken at fixed $m$. Now let $m\to\infty$.

**What is new here.** The continuum fact behind A(a) is that a positive energy is not a sum of positive operators each localised away from an open set, in the spirit of Epstein, Glaser and Jaffe on the energy density. For fixed-range frustration-free chains the failure of a $1/n$ gap is known from finite-size gap criteria, where a closing gap is $O(n^{-2})$ (§11). A(a)–(b) need no projector structure, no fixed range and no exact zero, and they bound the defect of a chain that does pass. I did not find them in the register or in a limited literature search. They say nothing about [L41](../../README.md), whose interaction is not one fixed finite-range density.

## 3. Theorem B. When does fusion matter?

Mobile particles can carry fusion spaces that the energy never sees. This section defines that situation, shows that it is incompatible with PR1, and bounds how far a passing chain must stay from it.

**Inputs.** The strand is $y=1\oplus B$ with one chosen vacancy, a cell is $Y=y^q$, and $n$ cells have $M=qn$ strands. For $J\subset\{1,\ldots,k\}$ let $\iota_J:B^{|J|}\to y^k$ fill the positions $J$ and put vacancies elsewhere. The **inert algebra** is
$$
\mathcal I_k=\operatorname{span}\{\iota_J(x_1\otimes\cdots\otimes x_p)\iota_{J'}^*:\ |J|=|J'|=p,\ x_i\in\operatorname{End}(B)\}\subset\operatorname{End}(y^k).
$$
It is a star algebra. Its elements move occupied strands and act on their multiplicity labels, and keep the ordered list $\vec a=(a_1,\ldots,a_p)$ of simple charges. Let $w=w^*\in\mathcal I_k$, let $W_n$ be the open sum of its translates on $y^M$ and $W_n^{\rm per}$ the periodic sum on $K_n$. Then
$$
K_n=\bigoplus_{\vec a}\mathbb C^{N(\vec a)}\otimes\bigoplus_z\operatorname{Hom}(Fz,a_1\cdots a_p),\qquad W_n=\bigoplus_{\vec a}\widehat W_{\vec a}\otimes1 .
$$
Write $\mu_n=\min_{\vec a}\min\operatorname{spec}\widehat W_{\vec a}$, $d_{\vec a}=\prod_id_{a_i}$, and per cell
$$
\sigma(w)=\liminf_n\frac1n\log\sum_{\vec a}d_{\vec a}\dim\ker(\widehat W_{\vec a}-\mu_n),\qquad
\Pi_w(x)=\liminf_n\frac1n\log\sum_{\vec a}d_{\vec a}\operatorname{Tr}e^{-x(\widehat W_{\vec a}-\mu_n)} .
$$
$\sigma(w)$ is the ground entropy of $w$ counted with quantum dimensions, so it includes everything stored in the idle fusion spaces. Clearly $\Pi_w(x)\ge\sigma(w)$ for $x\ge0$. If $w$ depends on occupation only and has, for large $n$, a ground state with at least $\nu n$ occupied strands, then $\sigma(w)\ge\nu\log d_B$.

Let $S_n$ be the sum of a fixed Hermitian density on the same cells with $\log\operatorname{Tr}_{K_n}e^{-sD_n}\le C/s$ for $0<s\le1$. A chain under (R) that passes PR1 has this by PR10 T-C (5), whose proof needs only the first purity test there. That test follows from the joint gap and heat bound at large $b_+$. For arbitrary unitaries $V_n$ on $K_n$ put
$$
\varepsilon=\liminf_n\frac1n\big\|V_nS_nV_n^*-W_n^{\rm per}\big\| .
$$

**Output B(a), proposed.** For every $x>0$, $\Pi_w(x)\le\dfrac Cx+2x\varepsilon$. Hence
$$
\varepsilon\ \ge\ \frac{\sigma(w)^2}{8C} .                                                      \tag{8}
$$
Moreover an inert density with $\sigma(w)>0$ fails the heat bound of PR1 for every exponent $p_0$.

**⟨1⟩1.** For every object $X$, $\sum_z\dim\operatorname{Hom}(Fz,X)\ge d_X$.

**Proof.** The adjoint of $F$ sends $X$ to an object of dimension $\sum_ad_a^2d_X=\mathcal Dd_X$, so $\sum_zd_z\dim\operatorname{Hom}(Fz,X)=\mathcal Dd_X$. Also $d_z\le\mathcal D$, since $\sum_zd_z^2=\mathcal D^2$.

**⟨1⟩2.** With $\varepsilon_n=\frac1n\|V_nS_nV_n^*-W_n^{\rm per}\|$, $\ V_nD_nV_n^*\le n\big[W_n-\mu_n+2(k-1)\|w\|+2n\varepsilon_n\big]$ on $K_n$.

**Proof.** At most $k-1$ translates cross the seam, so $\|W_n^{\rm per}-W_n\|\le(k-1)\|w\|$. This bounds $V_nS_nV_n^*$ above by $W_n+(k-1)\|w\|+n\varepsilon_n$. It also gives $e_n\ge\min\operatorname{spec}S_n\ge\mu_n-(k-1)\|w\|-n\varepsilon_n$.

**⟨1⟩3.** $\log\operatorname{Tr}_{K_n}e^{-sD_n}\ge-2sn\big[(k-1)\|w\|+n\varepsilon_n\big]+\log\sum_{\vec a}d_{\vec a}\operatorname{Tr}e^{-sn(\widehat W_{\vec a}-\mu_n)}$ for $s>0$.

**Proof.** The trace of the exponential is monotone in the exponent and unitarily invariant. Use ⟨1⟩2, the decomposition of $W_n$ and ⟨1⟩1 for $X=a_1\cdots a_p$.

**⟨1⟩4.** The first inequality holds.

**Proof.** Put $s=x/n$ in ⟨1⟩3 with $n\ge x$, use the heat bound $Cn/x$ on the left, divide by $n$ and take the limit along a subsequence with $\varepsilon_n\to\varepsilon$.

**⟨1⟩5.** Equation (8) holds.

**Proof.** If $\sigma=\sigma(w)>0$, take $x=2C/\sigma$ in $\sigma\le C/x+2x\varepsilon$.

**⟨1⟩QED.** For $S_n=W_n^{\rm per}$ take $V_n=1$, so $\varepsilon_n=0$. Fix $s\in(0,1]$ with $4s(k-1)\|w\|\le\sigma$. The last sum in ⟨1⟩3 is at least its kernel part, so for large $n$ the right side is at least $-\frac{\sigma n}2+\frac{3\sigma n}4=\frac{\sigma n}4$. No bound independent of $n$ holds at this $s$.

**The test.** *Fusion is active in $S_n$* means that the distance per cell from $S_n$ to the unitary orbit of every inert density of positive ground entropy is positive. (8) makes this necessary for PR1 under reflection, with a number. The unitaries $V_n$ are arbitrary, so transport that is only a change of gauge along the ring counts as inert. For one invertible species and an inert density with a nondegenerate ground state on positions, $\sigma=0$ and the test is empty. That is correct, since no fusion space is left idle.

**Output B(b), proposed. A bound that can be read from the bond.** Let $N_{\rm occ}$ count occupied strands and let $X^{(c)}$ be the part of $X$ that raises it by $c$. For every $w\in\mathcal I_k$ and $c\ne0$, $\|S_n-W_n^{\rm per}\|\ge\|S_n^{(c)}\|$.

**⟨1⟩1.** $\|X^{(c)}\|\le\|X\|$ for every $X$ on $K_n$.

**Proof.** $X^{(c)}=\int_0^1e^{2\pi\mathrm i\vartheta(N_{\rm occ}-c)}Xe^{-2\pi\mathrm i\vartheta N_{\rm occ}}\,d\vartheta$.

**⟨1⟩QED.** $W_n^{\rm per}$ commutes with $N_{\rm occ}$, so $(S_n-W_n^{\rm per})^{(c)}=S_n^{(c)}$. Apply ⟨1⟩1.

This bound depends on the sum $S_n$ only, so lattice divergences do not affect it. It is evaluated for the explicit rule in §4.5.

## 4. Theorem C. Strict positivity of the turned bond

### 4.1 The rule

**Site.** Let $V$ be symmetrically self-dual with $1\not\subset V$, such that $u=1\oplus V$ generates $\mathcal C$. One choice works for every input. With $X_0$ the sum of all nonunit simples take
$$
V=X_0\oplus\bar X_0,\qquad r_V=R_{X_0}+\bar R_{X_0},\qquad r=i+r_V,\qquad D=d_u=1+2d_{X_0},
$$
where $i:1\to11\subset uu$ is the vacancy pair and $R_{X_0},\bar R_{X_0}$ are the two standard cups. The sum of both orders makes $r$ one cup for both zigzags, whatever the Frobenius–Schur indicators. The cell is $Y=uu\ni1$. A smaller $V$ is allowed whenever it is symmetrically self-dual and generating.

**Cone.** Let $u$ be any strand with one symmetric standard cup $r$ for both zigzags such that $uu$ generates $\mathcal C$. The site above is an example, and $1\subset u$ is not needed here. Put
$$
\mathcal M_u=\{(Q,\kappa):\ Q=Q^*=Q^\vee\ge0\ \text{in}\ \operatorname{End}(uu),\ \ \kappa=\kappa^*=\kappa^\vee\in\operatorname{End}(u)\},
$$
$$
T=S^{-1}(Q),\qquad L=\sum_{i=1}^{2N}(T_{i,i+1}+\kappa_i),\qquad S_N=-L .                          \tag{9}
$$
This is a closed convex cone, finite-dimensional and determined by finite data. The energy is one-strand periodic and has range two in strands. The common subtraction is $-\Lambda$ with $\Lambda=\max\operatorname{spec}L$ on the unit ring, and $D_N=N(\Lambda-L)$ on $N$ cells.

**Strict cone.** These are the pairs for which $(1-e)Q(1-e)$ is positive definite on the range of $1-e$, in every simple block. Since $S^{-1}(rr^*)=1$, adding $xrr^*$ to $Q$ only adds the number $x$ to $T$. For large $x$ it makes $Q$ positive definite. A point of the strict cone can therefore be normalised to $Q\ge q_01$ with $q_0>0$.

### 4.2 A nondegenerate joint ground is generic under reflection

**Inputs.** $u$ is any strand with one symmetric standard cup $r$ for both zigzags such that $uu$ generates $\mathcal C$. Here $1\subset u$ is not needed. A **reflected ring** has $2M$ strands, $M\ge3$. Its right half $X=u^M$ carries an open sum $H=\sum_{j=1}^{M-1}T_j+\sum_{j=1}^M\kappa_j$ of Hermitian terms, $T_j$ on strands $j,j+1$ and $\kappa_j$ on strand $j$. Its left half carries the transpose of this sum. The two links between the halves carry one bond $T_0$. Let $L$ be the total sum in all punctures. Assume
$$
\begin{gathered}
T_0=T_0^*=T_0^\vee,\qquad Q:=S(T_0)\ge q_01,\quad q_0>0,\\
(1-e)S(T_j)(1-e)\ \text{is invertible on the range of }1-e\quad(1\le j<M).
\end{gathered}                                                                                  \tag{St}
$$
Put $W=u^{M-1}$ and use the maps $J_Z,U_Z,j_Z$ of [PR103 §1](../branching-turn.md) with $N=M$, and
$$
\Phi_L(B)=J_Z^*(Q\otimes B)J_Z,\quad \Phi_R(B)=j_Z^*(B\otimes Q)j_Z,\quad \mathcal L_Z(B)=H_ZB+BH_Z+\Phi_L(B)+\Phi_R(B).
$$

**Output C(a), proposed.** The largest eigenvalue $\Lambda$ of $L$ on $\bigoplus_z\operatorname{Hom}(Fz,u^{2M})$ is simple and lies in the unit puncture. The matrix $A_0\in\operatorname{End}(X)$ of the unit ground is strictly positive in every block. For $Z$ any direct sum of underlying central objects put $P_0=A_0\otimes1_Z$, $C=P_0^{1/2}$, $V_L=(Q^{1/2}\otimes1)J_Z$, $V_R=(1\otimes Q^{1/2})j_Z$, $\sigma_L(F)=1_{uu}\otimes F$, $\sigma_R(F)=F\otimes1_{uu}$, $W_b=\sigma_b(C)V_bC^{-1}$ and $\tau(F)=\operatorname{Tr}(P_0^2F)$. Every eigenmatrix $B=CFC$ of $\mathcal L_Z$ with eigenvalue $\lambda$ satisfies
$$
2(\Lambda-\lambda)\,\tau(F^*F)=\sum_{b=L,R}\tau\big(D_b(F)^*D_b(F)\big),\qquad D_b(F)=\sigma_b(F)W_b-W_bF .        \tag{10}
$$
This applies to the following two classes, in every unitary fusion category.

- (i) All data $(u,r,A,B)$ of PR10 under (R) with $S(A)>0$ on the range of $1-e$ and $(1-e)S(B)(1-e)$ invertible there, on $n$ cells for every even $n\ge4$. These two conditions hold on a relatively open dense subset of the data under (R).
- (ii) Every point of the strict cone, on $N$ cells for every $N\ge3$.

**⟨1⟩1.** The two classes are reflected rings with (St), up to a scalar in $L$. The conditions in (i) are open and dense under (R).

> **⟨2⟩1.** Class (i).
>
> **Proof.** (R) gives $S(B)=S(B)^*=S^{-1}(B)$, so $B^\vee=S^2(B)=B$, and likewise $A^\vee=A$. As $n$ is even, two internal links are opposite. Cutting there gives $M=n$, and each half carries the palindromic list $B,A,B,\ldots,B$. Put $T_0=A+x_0$ with $x_0>0$. Then $S(T_0)=S(A)+x_0rr^*>0$, because $S(A)r=0$.
>
> **⟨2⟩2.** Class (ii).
>
> **Proof.** Any two opposite links can be cut. Take $T_0=T+x_0$ normalised as in §4.1, $T_j=T$ and $\kappa_j=\kappa$. By PR20.1, $S^2(Q)=Q^\vee=Q$ gives $S(Q)=S^{-1}(Q)=T$. Then $T^*=S^{-1}(Q)^*=S(Q)=T$, $T^\vee=S^2(T)=S(Q)=T$ and $S(T)=Q$.
>
> **⟨2⟩QED.** Openness is clear. For density replace $A$ by $A+\epsilon(rr^*-D^{-1})$, whose turn is $S(A)+\epsilon(1-e)$. The determinants of $(1-e)S(B)(1-e)$ on the blocks of $1-e$ are polynomials in $B$ on the real vector space $B=B^*=B^\vee$. They equal one at $B=rr^*$, so each is nonzero on an open dense set.

**⟨1⟩2.** $\mathcal L_Z$ is self-adjoint and its block on $\operatorname{Hom}(Xa_z,X)$ is unitarily equivalent to $L$ in the puncture $z$. The maps $\Phi_L,\Phi_R$ preserve positivity. For $B\ge0$ in $\operatorname{End}(XZ)$,
$$
\Phi_L(B)\ge q_0\,1_u\otimes\operatorname{ptr}^L_uB,\qquad B\le D\,1_u\otimes\operatorname{ptr}^L_uB .                     \tag{11}
$$

**Proof.** The first two sentences are PR103.1 ⟨1⟩1–2. At the two cuts that proof uses only $T_0=T_0^*=T_0^\vee$ and $S(T_0)\ge0$. Of the open terms it uses only that the left half carries the transpose, which becomes right multiplication by $H_Z$. For (11), $J_Z^*(1_{uu}\otimes B)J_Z=1_u\otimes\operatorname{ptr}^L_uB$, and $B=J_Z^*(rr^*\otimes B)J_Z$ by a zigzag. Insert $Q\ge q_0$ and $rr^*\le D$.

**⟨1⟩3.** *Commutant lemma.* If $G\in\operatorname{End}(XZ)$ commutes with $H_Z$ and $G=1_u\otimes G_1$, then $G=1_X\otimes g$ with $g\in\operatorname{End}(Z)$.

> **⟨2⟩1.** **Suppose** $G=1_{u^j}\otimes G_j$ with $1\le j<M$. Put $B_j=u^{M-j-1}Z$, $k_j=\operatorname{ptr}^L_uT_j$ and $T_j^\circ=T_j-1_u\otimes D^{-1}k_j$. Then $[(T_j^\circ+x)\otimes1_{B_j},1_u\otimes G_j]=0$ for every number $x$.
>
> **Proof.** In $[H_Z,G]=0$ the terms contained in the first $j$ strands drop out. Normalised trace over the first $j-1$ strands leaves $[T_j\otimes1_{B_j}+1_u\otimes H',1_u\otimes G_j]=0$, with $H'$ the sum of the terms to the right of strand $j$. Subtract $1_u\otimes D^{-1}\operatorname{ptr}^L_u$ of this identity. The $H'$ term cancels.
>
> **⟨2⟩2.** $S(T_j^\circ+x)$ is invertible for all but at most one real $x$.
>
> **Proof.** By (1) and $k_j=k_j^*$, $S(T_j^\circ+x)=S(T_j)+r\,\big(xr-D^{-1}(k_j\otimes1)r\big)^*$. On every nonunit block this is $S(T_j)$, which is invertible there by (St). On the unit block use an orthonormal basis of $\operatorname{Hom}(1,uu)$ whose first vector is $r/\sqrt D$. The added term changes only the first row, and $x$ enters only the first diagonal entry, as $Dx$. So the determinant is affine in $x$, and the coefficient of $x$ is $D$ times the determinant of $(1-e)S(T_j)(1-e)$ on $r^\perp$. This is nonzero by (St).
>
> **⟨2⟩3.** $G_j=1_u\otimes G_{j+1}$.
>
> **Proof.** Fix $x$ as in ⟨2⟩2 and put $C'=T_j^\circ+x$. A zigzag gives
> $$
> M_j:=(1_u\otimes C'\otimes1_{B_j})(r\otimes1_{uB_j})=(S(C')\otimes1_{uB_j})(1_u\otimes r\otimes1_{B_j}).
> $$
> By ⟨2⟩1, $(1_{uu}\otimes G_j)M_j=M_jG_j$. Cancel the invertible factor $S(C')$, which acts on the first two outputs only. This leaves $(1_{uu}\otimes G_j)(1_u\otimes r\otimes1)=(1_u\otimes r\otimes1)G_j$. Apply $1_u\otimes r^*\otimes1$ to get $1_u\otimes\operatorname{ptr}^L_uG_j=DG_j$.
>
> **⟨2⟩QED.** Start with $j=1$ and iterate to $j=M$.

**⟨1⟩4.** The top eigenspace of $\mathcal L_1$ is spanned by one strictly positive matrix $A_0$, normalised by $\operatorname{Tr}A_0^2=1$. Call its eigenvalue $\Lambda$.

> **⟨2⟩1.** There is a nonzero top matrix $A_0\ge0$. If $p$ is the support of such a matrix, then $[p,H]=0$ and $p=1_u\otimes p_1$.
>
> **Proof.** The exponentials of the open terms are congruences and those of $\Phi_L,\Phi_R$ are positive series. By the Lie product limit the top projection preserves the positive cone, which spans, so it does not kill it. Compress $\mathcal L_1(A_0)=\Lambda A_0$ by $1-p$ on both sides. The two positive cut terms have zero compression, so $\Phi_b(A_0)(1-p)=0$. The mixed block then gives $(1-p)HA_0=0$, hence $[p,H]=0$. By (11) the positive matrix $1_u\otimes\operatorname{ptr}^L_uA_0$ is at most $q_0^{-1}\Phi_L(A_0)$, which lives on $p$, and at least $D^{-1}A_0$. So its support is $p$, and that support has the form $1_u\otimes p_1$.
>
> **⟨2⟩2.** $p=1$ for every such matrix.
>
> **Proof.** ⟨1⟩3 with trivial $Z$ gives $p=1_X\otimes g$ with $g$ a scalar.
>
> **⟨2⟩QED.** The top eigenspace is closed under adjoints. If it contained a Hermitian $A_2$ not proportional to $A_0$, then $A_0^{-1/2}A_2A_0^{-1/2}$ would not be scalar, and for one real $s$ the matrix $A_0+sA_2$ would be nonzero, positive and singular. This contradicts ⟨2⟩2.

**⟨1⟩5.** $\mathcal L_Z(A_0\otimes1_Z)=\Lambda\,A_0\otimes1_Z$, and (10) holds. In particular $\lambda\le\Lambda$ for every eigenvalue of $\mathcal L_Z$.

**Proof.** The first claim is PR103.1 ⟨1⟩QED, by naturality of the crossing at $r$ and at $Q$. The identity is PR103.2 ⟨1⟩1–2, which uses only this, $P_0>0$ and self-adjointness of $\mathcal L_Z$. Its right side is nonnegative and $\tau$ is faithful.

**⟨1⟩6.** **Suppose** $\lambda=\Lambda$ and put $G=C^{-1}FC$. Then $[G,H_Z]=0$, $G=1_u\otimes G_1$ and $U_ZGU_Z^*=G_2\otimes1_u$.

**Proof.** Both squares in (10) vanish. PR103.2 ⟨1⟩3 gives $[G,H_Z]=0$ and $\sigma_b(G)V_b=V_bG$. As $\sigma_L(G)$ commutes with $Q^{1/2}\otimes1$, and $\sigma_R(G)$ with $1\otimes Q^{1/2}$, cancel these invertible factors: $\sigma_L(G)J_Z=J_ZG$ and $\sigma_R(G)j_Z=j_ZG$. Close the middle cup in the first. Conjugate the second by $U_Z$ and close its cup.

**⟨1⟩7.** In the situation of ⟨1⟩6, $B=P_0(1_X\otimes g)$ with $g$ a central endomorphism of $Z$.

> **⟨2⟩1.** $G=1_X\otimes g$, and $(1_u\otimes g)e_u=e_u(g'\otimes1_u)$ for some $g'\in\operatorname{End}(Z)$, where $e_u:Zu\to uZ$ is the crossing.
>
> **Proof.** The first claim is ⟨1⟩6 with ⟨1⟩3. The last identity of ⟨1⟩6 reads $1_W\otimes e_u^*(1_u\otimes g)e_u=G_2\otimes1_u$. Take the normalised trace over $W$.
>
> **⟨2⟩2.** Also $(1_u\otimes g')e_u=e_u(g\otimes1_u)$.
>
> **Proof.** Multiplicativity and naturality of the crossing at $r^*$ give $e_u^*=(r^*\otimes1_{Zu})(1_u\otimes e_u\otimes1_u)(1_{uZ}\otimes r)$. Insert $1_u\otimes g'$ on the right of this formula and use ⟨2⟩1. This gives $e_u^*(1_u\otimes g')=(g\otimes1_u)e_u^*$.
>
> **⟨2⟩QED.** Composing ⟨2⟩1 and ⟨2⟩2, $g$ commutes with the crossing at $uu$. It commutes with the crossing at every object by multiplicativity, naturality and generation by $uu$. As $G$ commutes with $C$, $F=G$ and $B=CGC$.

**⟨1⟩QED.** Take $Z=\bigoplus_zFz$, each simple once, and a puncture vector as the block $Fz\to1$ of $B$. By ⟨1⟩5 no eigenvalue of $L$ exceeds $\Lambda$. By ⟨1⟩7 a vector with eigenvalue $\Lambda$ is given by a central arrow $z\to1$. It vanishes for $z\ne1$ and is a scalar for $z=1$.

**Relation to the register.** PR10 T-A gives a top *attained* in the unit puncture. C(a) makes it unique for generic data. PR103 reached this for one repeated bond from three tests. PR107 found a small ball around one Haagerup bond. The new steps are the comparison (11), the affine determinant in ⟨2⟩2 of the lemma, and the use of different bonds. The degenerate controls in the register violate (St), as they must. In the dimer seed of PR66.4 one has $B=0$. In the coexistence example PR66.5 the turn $S(A)$ has a kernel beyond the cup.

### 4.3 Uniform local probabilities

**Inputs.** A point of the strict cone, normalised to $Q\ge q_01$ with $q_0>0$, and $N\ge3$. Put
$$
\begin{gathered}
C_1=(1+\|T\|)(1+5\|T\|+4\|\kappa\|),\quad C_2=e^{\|T\|}(1+\|T\|)C_1,\quad C_3=q_0^{-1}(\sqrt5+C_2+\sqrt2\|T\|),\\
C_4=D^{3/2}C_3^{1/2},\quad C_5=C_4+2,\quad c=C_5^{-8/7}.
\end{gathered}
$$

**Output C(b), proposed.** Let $1\le k\le N$, let $0\le E\le1$ be a word on $k$ consecutive strands, $\overline{\operatorname{Tr}}_kE=D^{-k}\operatorname{Tr}E$, let $\psi$ be any unit vector in the joint space, and $\delta=\langle\psi,(\Lambda-L)\psi\rangle$. Then
$$
\langle\psi,E\psi\rangle+\delta\ \ge\ \big(c\,\overline{\operatorname{Tr}}_kE\big)^{8^k} .                    \tag{12}
$$

**⟨1⟩1.** A unit vector in one puncture can be replaced by a matrix $A\ge0$ in $\operatorname{End}(X)$, $X=u^N$, with $\operatorname{Tr}A^2=1$, the same expectations $\operatorname{Tr}(EA^2)$ of words on the right half, and $\langle A,(\Lambda-\mathcal L_1)A\rangle\le2\delta$. The word $E$ may be placed on the first $k$ strands of $X$.

**Proof.** This is PR103.3 ⟨1⟩1. Its only spectral input is $\mathcal L_Z\le\Lambda$ for central direct sums, which is ⟨1⟩5 of C(a).

**⟨1⟩2.** Put $\mathcal K=\mathcal L_1-\Lambda\le0$, $\Phi=\Phi_L$, $\mathcal R=\mathcal K-\Phi$ and $A'=e^{\mathcal K}A$. Then $A'\ge0$, $\|A'-A\|_2\le\sqrt{2\delta}$, $\|\mathcal RA'\|_2\le C_1$ and $\|\mathcal R\Phi A'\|_2\le C_1$.

**Proof.** $e^{\mathcal K}$ preserves positivity as in C(a) ⟨1⟩4. Use $(1-e^{-x})^2\le x$ and $xe^{-x}\le1$ for $x\ge0$, so $\|\mathcal KA'\|_2\le1$. In ring coordinates $\Phi$ is multiplication by one bond, so $\|\Phi\|\le\|T\|$. Only its two neighbours and the terms $\kappa$ on its two strands contribute to $[\mathcal K,\Phi]$, so $\|[\mathcal K,\Phi]\|\le4\|T\|^2+4\|\kappa\|\|T\|$. Finally $\mathcal R\Phi A'=\Phi\mathcal KA'+[\mathcal K,\Phi]A'-\Phi^2A'$.

**⟨1⟩3.** For $0<t\le1$ put $D_1(t)=\int_0^te^{(t-s)\mathcal R}\Phi e^{s\mathcal R}A'\,ds$. Then $0\le D_1(t)\le e^{t\mathcal K}A'$ and $\|D_1(t)-t\Phi(A')\|_2\le C_2t^2$.

**Proof.** $D_1$ is the first-order term of the Dyson series of $e^{t(\mathcal R+\Phi)}A'$. All its terms are positive, since $e^{s\mathcal R}$ and $\Phi$ preserve positivity. For the second claim, $\mathcal R\le\|T\|$ gives $\|e^{s\mathcal R}\|\le e^{s\|T\|}$. Replace the two propagators by the identity one after the other, with errors at most $e^{t\|T\|}\|T\|sC_1$ and $e^{t\|T\|}(t-s)C_1$ by ⟨1⟩2, and integrate.

**⟨1⟩4.** Let $x=\operatorname{Tr}(EA^2)$ and $y=x+\delta\le1$. Then $\|E^{1/2}\Phi(A)E^{1/2}\|_2\le q_0C_3\,y^{1/4}$.

**Proof.** $\|\cdot\|_2$ is monotone on positive matrices, and $\|E^{1/2}AE^{1/2}\|_2\le\sqrt x$. The spectral theorem gives $\|e^{t\mathcal K}A'-A\|_2\le\sqrt{2(1+t)\delta}\le2\sqrt\delta$. With ⟨1⟩3, $t\|E^{1/2}\Phi(A')E^{1/2}\|_2\le\sqrt x+2\sqrt\delta+C_2t^2$. Here $\sqrt x+2\sqrt\delta\le\sqrt{5y}$, and $\|\Phi(A)-\Phi(A')\|_2\le\|T\|\sqrt{2\delta}$. Take $t=y^{1/4}$. If $y=0$ let $t\to0$.

**⟨1⟩5.** Let $E'=D^{-1}\operatorname{ptr}^L_uE$ and $x'=\operatorname{Tr}((1_u\otimes E')A^2)$. If $y\le1$ then $x'\le C_4\,y^{1/8}$.

> **⟨2⟩1.** Put $\bar B=1_u\otimes\operatorname{ptr}^L_uA$. Then $q_0\bar B\le\Phi(A)$, $A\le D\bar B$, $\|\bar B\|_2\le D$ and $\operatorname{Tr}((1_u\otimes E')\bar B^2)=\operatorname{Tr}(E\bar B^2)$.
>
> **Proof.** The first two are (11). $D^{-1}\bar B$ is the orthogonal projection of $A$ onto $1_u\otimes\operatorname{End}(u^{N-1})$. The last identity holds because $\bar B^2$ lies in that subalgebra.
>
> **⟨2⟩2.** For a positive matrix $M$ and an effect $F$, $\|F^{1/2}MF^{1/2}\|_2^2\le\operatorname{Tr}(FM^2)\le\|F^{1/2}MF^{1/2}\|_2\|M\|_2$.
>
> **Proof.** This is PR103.3 ⟨1⟩4 ⟨2⟩2.
>
> **⟨2⟩QED.** By ⟨2⟩1–2 and ⟨1⟩4, $\operatorname{Tr}((1_u\otimes E')\bar B^2)\le\|E^{1/2}\bar BE^{1/2}\|_2D\le DC_3y^{1/4}$. By ⟨2⟩2 for $A$, then $A\le D\bar B$, then ⟨2⟩2 for $\bar B$, $x'\le D\operatorname{Tr}((1_u\otimes E')\bar B^2)^{1/2}\le D^{3/2}C_3^{1/2}y^{1/8}$.

**⟨1⟩6.** Equation (12) holds in one puncture.

**Proof.** The matrix $A$ is a unit vector of the unit ring with deficit $\delta'\le2\delta$. By ⟨1⟩5, $\min(1,x'+\delta')\le C_5\min(1,x+\delta)^{1/8}$, which is trivial if $x+\delta>1$. Repeat with $A$ and $E'$ in place of $\psi$ and $E$. After $k$ steps the effect is the number $\overline{\operatorname{Tr}}_kE$, and the accumulated constant is at most $C_5^{1+1/8+1/64+\cdots}=C_5^{8/7}$.

**⟨1⟩QED.** Both sides of (12) are averages over the components of $\psi$ in the punctures, and the bound does not depend on the puncture.

PR103.3 has the same form with exponent $4(p+1)$ per strand, where $p$ is the degree of a polynomial for a top projection. Here strict positivity of the turn gives exponent $8$ and explicit constants.

### 4.4 Energy bounds and the reduction to one ring

**Output C(c), proposed.** Every $(Q,\kappa)\in\mathcal M_u$ gives data satisfying hypothesis (R) of PR10 on cells $Y=uu$, with density $h_j=-B_j-\frac12(A_j+A_{j+1})$ and
$$
A=S^{-1}\big((1-e)Q(1-e)\big),\qquad B=A+(\phi+\kappa)\otimes1_u+1_u\otimes(\phi+\kappa)+\text{const},                       \tag{13}
$$
for some $\phi=\phi^*=\phi^\vee\in\operatorname{End}(u)$ depending linearly on $Q$. Hence on all sufficiently large even $N$ the joint top lies in the unit puncture, PR10 (2)–(3) and PR1 (II) hold, and
$$
\|P_N(K)E_{m,N}P_N(K)\|\le4K+\pi^2\|A\|m^2\qquad(m\not\equiv0\bmod N,\ K\ge0).                  \tag{14}
$$

**⟨1⟩1.** $S^{-1}(Q)-A=1_u\otimes f+f^\vee\otimes1_u+c_0$ with $f=f^*$ and $c_0\in\mathbb R$.

> **⟨2⟩1.** Let $\phi_0\in\operatorname{End}(u)$ be defined by $D^{-1}Qr=(\phi_0^*\otimes1)r$. Then $S^{-1}(eQ+Qe-eQe)=1_u\otimes\phi_0+(\phi_0^*)^\vee\otimes1_u+c_0$ with $c_0=-D^{-2}r^*Qr$.
>
> **Proof.** $eQ=r\big((\phi_0^*\otimes1)r\big)^*=S(1_u\otimes\phi_0)$ by (1). Its adjoint is $Qe=S^{-1}(1_u\otimes\phi_0^*)$, and $S^{-2}$ is the transpose, which sends $1_u\otimes k$ to $k^\vee\otimes1_u$. Finally $S^{-1}(rr^*)=1$.
>
> **⟨2⟩2.** $\phi_0-\phi_0^*$ is an imaginary scalar.
>
> **Proof.** $S^{-1}(Q)$ and $A$ are invariant under the transpose, since $e^\vee=e$. So is the operator in ⟨2⟩1, which gives $1_u\otimes(\phi_0-\phi_0^*)=(\phi_0-\phi_0^*)^\vee\otimes1_u$.
>
> **⟨2⟩QED.** Take $f=\frac12(\phi_0+\phi_0^*)$. The imaginary scalars cancel between the two terms.

**⟨1⟩2.** With $\phi=f+f^\vee$, the sum of $A$ over the pairs inside the cells and of $B$ over the pairs across the cells is $L$.

**Proof.** Every strand is the second strand of one link and the first of the next, so it receives $f+f^\vee+\kappa$ in $L$. It lies in exactly one $B$ pair. Put $2c_0$ per cell into $B$.

**⟨1⟩3.** (R) holds.

**Proof.** $S(A)=(1-e)Q(1-e)\ge0$ and $S(A)r=0$. Also $B=B^*=B^\vee$, so $S(B)^*=S^{-1}(B)=S^{-1}(S^2(B))=S(B)$. The strand has one cup for both zigzags, and $Y=uu$ contains $1$ and generates.

**⟨1⟩QED.** Apply PR10 T-A and T-B. For (14) use PR10 (2) with $t_j=1\pm\frac12\cos(2\pi mj/N+\vartheta)$. Since $t_j\ge\frac12$, $(\sqrt{t_j}-\sqrt{t_{j-1}})^2\le\frac12(t_j-t_{j-1})^2$, and $\sum_j(t_j-t_{j-1})^2\le N\sin^2(\pi m/N)\le\pi^2m^2/N$. So $D_N\pm\frac12\operatorname{Re}(e^{\mathrm i\vartheta}E_{m,N})\ge-\frac14\pi^2\|A\|m^2$. On the band this bounds each real part by $2K+\frac12\pi^2\|A\|m^2$, and the norm of an operator is at most twice the supremum of the norms of the real parts of its phase multiples. A nonzero multiple $m$ of $N$ costs $O(N^2)\le O(m^2)$, so (II) holds.

**Output C(d), proposed.** For the chain of any $(Q,\kappa)\in\mathcal M_u$ on the even cell numbers, all four PR1 conditions hold if and only if the unit-ring tests (U), (S) or (H), (O) and (V) of [PR68 §2](../neutral-reconstruction.md) hold.

**⟨1⟩QED.** C(c) supplies the inputs of PR68.1, whose output is the claim.

### 4.5 Explicit members with branching

**Inputs.** The site of §4.1. Let $\lambda:V\to V1$ and $\rho:V\to1V$ be the two inclusions into $uu$, and $\theta(f)=(f^*)^\vee$ on $\operatorname{Hom}(V,uu)$. This is an antilinear involution with $\theta(\lambda)=\rho$, and it preserves $\operatorname{Hom}(V,VV)$. If that space is nonzero choose a nonzero fixed vector $m=\theta(m)$. Otherwise $m=0$. For real $\alpha\ne0$ and $\mu\ge0$ put
$$
W=\alpha(\lambda+\rho)+m,\qquad Q_\mu=1+WW^*+\mu\,ii^* .                                          \tag{15}
$$

**Output C(e), proposed.** $(Q_\mu,0)\in\mathcal M_u$ and $Q_\mu\ge1$, so C(a)–(d) apply with $q_0=1$. The bond is
$$
\begin{aligned}
T_\mu={}&rr^*+\alpha^2\big[\rho\lambda^*+\lambda\rho^*+r_Vi^*+ir_V^*\big]+\alpha\,S^{-1}(m\rho^*+\rho m^*)+\alpha\,S^{-1}(m\lambda^*+\lambda m^*)\\
&+S^{-1}(mm^*)+\mu\,ii^* .
\end{aligned}                                                                                    \tag{16}
$$
In order these are the cup, the two hops, pair creation and annihilation, splitting of a particle into a pair on either side, the adjoint fusions, a particle exchange term, and a reward for vacancy pairs. Branching is present exactly when $m\ne0$, and a choice $m\ne0$ exists for every nontrivial $\mathcal C$ except $\mathrm{Vec}^\omega_{\mathbb Z_2}$ with the universal $V$. For each of these processes, with block $X$ in (16) and $E_X=X^*X/\|X\|^2$, every unit vector $\psi$ of any puncture with $\langle\psi,D_N\psi\rangle\le K$ satisfies at every link and strand
$$
\langle E_X\rangle\ge\big(c\,\overline{\operatorname{Tr}}_2E_X\big)^{64}-\tfrac KN,\qquad
\langle1-p\rangle\ge\big(c\,d_V/D\big)^8-\tfrac KN,\qquad
\langle p\rangle\ge\big(c/D\big)^8-\tfrac KN,                                                       \tag{17}
$$
where $p$ is the vacancy projection on a strand. The distance per cell to every inert sum on the strand $u$ is at least
$$
\max\Big(\tfrac12(1+\alpha^2)\sqrt{d_V},\ \tfrac{|\alpha|}3\sqrt{\operatorname{Tr}_V(m^*m)/d_V}\Big)-o(1).              \tag{18}
$$

**⟨1⟩1.** $W^*r=0$ and $(WW^*)^\vee=WW^*$. Hence $(Q_\mu,0)\in\mathcal M_u$.

**Proof.** $W^*r\in\operatorname{Hom}(1,V)=0$. Adjoint and transpose commute for a symmetric standard cup, so $(WW^*)^\vee=(W^*)^\vee W^\vee=\theta(W)\theta(W)^*=WW^*$. Also $(ii^*)^\vee=ii^*$.

**⟨1⟩2.** *Block rule.* If $F$ maps the block $(b,c)$ to $(f_1,f_2)$, then $S^{-1}(F)$ maps $(\bar f_1,b)$ to $(f_2,\bar c)$. Equation (16) follows.

**Proof.** In $S^{-1}(F)=(r^*\otimes1_{uu})(1_u\otimes F\otimes1_u)(1_{uu}\otimes r)$ the first input is paired with the first output of $F$, the second input is the first input of $F$, and the second input of $F$ is paired with the last output. So $\rho\rho^*$, $\lambda\lambda^*$, $\lambda\rho^*$, $\rho\lambda^*$ go to $r_Vi^*$, $ir_V^*$, $\rho\lambda^*$, $\lambda\rho^*$ by one zigzag each. The blocks $m\rho^*$ and $\rho m^*$ go to maps $V1\to VV$ and $1V\to VV$. The blocks $m\lambda^*$ and $\lambda m^*$ go to maps $VV\to V1$ and $VV\to1V$. The block $mm^*$ goes to a map $VV\to VV$. Also $S^{-1}(1)=rr^*$ and $S^{-1}(ii^*)=ii^*$.

**⟨1⟩3.** For the universal $V$, $\operatorname{Hom}(V,VV)=0$ only if $\mathcal C\simeq\mathrm{Vec}^\omega_{\mathbb Z_2}$.

**Proof.** If some $d_b>1$, then $b\bar b$ contains a nonunit $a$, and $a,b,\bar b\subset V$. If all simples are invertible and there are at least three, choose $a\ne1$ and $b\notin\{1,a\}$. Then $a=b\otimes(b^{-1}a)$ with both factors nonunits.

**⟨1⟩4.** (17) holds.

**Proof.** Apply (12) with $k=2$ and $k=1$. The deficit is at most $K/N$.

**⟨1⟩5.** (18) holds.

> **⟨2⟩1.** The part of $L$ that raises occupation by two is $(1+\alpha^2)\sum(r_Vi^*)$, and $\frac1N\|L^{(2)}\|\ge\frac12(1+\alpha^2)\sqrt{d_V}$.
>
> **Proof.** On $N$ disjoint pairs take the product of the unit vectors $\frac1{\sqrt2}(i+r_V/\sqrt{d_V})$. Each pair contributes $\frac12(1+\alpha^2)\sqrt{d_V}$. On a link between two pairs the output would have exactly one occupied strand in a pair, which the bra does not contain.
>
> **⟨2⟩2.** The part that raises occupation by one is $\alpha\sum S^{-1}(m\rho^*+\rho m^*)$, and $\frac1N\|L^{(1)}\|\ge\frac{|\alpha|}3\sqrt{\operatorname{Tr}_V(m^*m)/d_V}-o(1)$.
>
> **Proof.** On blocks of three strands let $a=r_V/\sqrt{d_V}$ on the first two and a vacancy on the third. Put $X=S^{-1}(m\rho^*)$ on strands $2,3$. The turn preserves $\|\cdot\|_2$ and $\rho^*\rho=1_V$, so $\|Xa\|^2=\|m\rho^*\|_2^2/d_V=\operatorname{Tr}_V(m^*m)/d_V$. Let $b=Xa/\|Xa\|$ and take the product of $\frac1{\sqrt2}(a+b)$, with the sign of $\alpha$ on $b$. Each block contributes $\frac{|\alpha|}2\|Xa\|$. No other link inside a block contributes, by its occupation pattern. On a link between blocks, closing the left block leaves a morphism $V\to1$, which is zero. There are $\lfloor2N/3\rfloor$ blocks.
>
> **⟨2⟩QED.** Use B(b) with $S_N=-L$.

**⟨1⟩QED.** C(a)–(d) apply by ⟨1⟩1 and $Q_\mu\ge1$. The remaining claims are ⟨1⟩2–5.

So every nontrivial input has explicit chains in which, on **all** states of bounded scaled energy and in **all** punctures, vacancies, particles and each elementary process have positive density uniformly in the size. §5 shows that this is not enough.

## 5. Theorem D. Density and coherent branching are not sufficient in any category

**Inputs.** $u$ is a strand as in §4.2 and $\mathcal M_u$ its cone. An **algebra in $u$** is a summand $\iota:A\to u$ with $\iota^*\iota=1_A$, $p_A=\iota\iota^*$, and morphisms $\mu:AA\to A$, $\eta:1\to A$ with the following properties.

- $\mu$ is associative with unit $\eta$, $\mu\mu^*=\beta1_A$ with $\beta>0$, and $(1_A\otimes\mu)(\mu^*\otimes1_A)=\mu^*\mu=(\mu\otimes1_A)(1_A\otimes\mu^*)$.
- The strand cup restricts to $A$, $(p_A\otimes1)r=(1\otimes p_A)r=(\iota\otimes\iota)r_A$ with $r_A=\mu^*\eta$.
- $A$ is simple. If $f\in\operatorname{Hom}(1,A)$ satisfies $\mu(f\otimes1)=\mu(1\otimes f)$, then $f$ is a multiple of $\eta$.

Put $Q_A=(\iota\otimes\iota)\mu^*\mu(\iota\otimes\iota)^*$. Examples are $A=1$ embedded as a vacancy, where $Q_A=ii^*$, and $A=X\bar X$ for any object $X\ne0$, with $\mu=1_X\otimes R_X^*\otimes1_{\bar X}$, $\eta=\bar R_X$ and $\beta=d_X$. The latter is simple, because $f=(g\otimes1)\bar R_X$ gives $g\otimes1_{\bar X}=1_X\otimes g'$, and a partial trace makes $g$ a scalar. Any strand can be enlarged to contain a given algebra, by adding it as a summand with its own cup. The adjoint $\mu^*$ splits a strand into pairs, with relative phases fixed by associativity. So $Q_A$ rewards the states in which all split and fuse histories are in phase.

**Output D(a), proposed. Full coherence is exactly solvable and carries no dynamics.** $S(Q_A)=Q_A$. Hence $(Q_A,0)\in\mathcal M_u$, with bond $T=Q_A$. On a ring of $k\ge3$ strands and in every puncture, the operators $P_i=\beta^{-1}(Q_A)_{i,i+1}$ are commuting projections. The rank $m^A_z$ of $\Pi_k=\prod_{i=1}^kP_i$ in puncture $z$ does not depend on $k$. The vector $m^A$ satisfies $m^A_1=1$ and $Cm^A=m^A$ for the torus matrix $C$ of PR10, and $\theta_z=1$ whenever $m^A_z>0$. For every projection $q\le p_A$ in $\operatorname{End}(u)$, $\Pi_kq_i\Pi_k=\frac{\operatorname{Tr}q}{d_A}\Pi_k$.

**⟨1⟩1.** $(1\otimes\mu)(r_A\otimes1)=\mu^*=(\mu\otimes1)(1\otimes r_A)$, and $S(Q_A)=Q_A$.

**Proof.** The Frobenius identity gives $(1\otimes\mu)(\mu^*\eta\otimes1)=\mu^*\mu(\eta\otimes1)=\mu^*$, and likewise on the other side. In $S(Q_A)$ the cup $r$ feeds the first input of $\mu$ and the cap $r^*$ closes the second output of $\mu^*$. The restriction of $r$ to $A$, the two identities and the adjoint of the second give $S(Q_A)=(\iota\otimes\iota)(1\otimes\mu)(\mu^*\otimes1)(\iota\otimes\iota)^*=Q_A$. So $S^{-1}(Q_A)=Q_A$ and $Q_A^\vee=S^2(Q_A)=Q_A\ge0$.

**⟨1⟩2.** *Exact refinement.* Let $J_j$ apply $\beta^{-1/2}\mu^*$ to strand $j$, taking $k-1$ strands to $k$. Then $J_1J_1^*=P_1$ and $\Pi_kJ_1=J_1\Pi_{k-1}$ for $k\ge4$. The $P_i$ commute, and $J_1$ maps $\operatorname{ran}\Pi_{k-1}$ isometrically onto $\operatorname{ran}\Pi_k$.

**Proof.** Frobenius and associativity give $(1\otimes\mu^*\mu)(\mu^*\otimes1)=(1\otimes\mu^*)\mu^*\mu=(\mu^*\otimes1)\mu^*\mu$. So on the ring $P_2J_1=J_1P_1$, where the last $P_1$ acts on $k-1$ strands. Then $P_2P_1=P_2J_1J_1^*=J_1P_1J_1^*$ is self-adjoint, and neighbours commute. The mirror identity gives $P_kJ_1=J_1P_{k-1}$ across the seam, after moving the base point by A1, in the rectangular form of [A47.1 ⟨1⟩2 ⟨2⟩2](../../torus-words.md). The other bonds do not meet the split strand, and $P_1J_1=J_1$. Multiply. On $\operatorname{ran}\Pi_{k-1}$, $J_1^*J_1=p_A=1$. If $v=\Pi_kv$, then $v=J_1J_1^*v$ and $\Pi_{k-1}J_1^*v=J_1^*v$.

**⟨1⟩3.** $m^A_1=1$.

> **⟨2⟩1.** Write $\mu_j:A^j\to A$ for the iterated product, $l_f=\mu(f\otimes1)$ and $\rho_f=\mu(1\otimes f)$. In the unit puncture $\operatorname{ran}(P_1\cdots P_{k-1})$ consists of the vectors $\mu_k^*f$, $f\in\operatorname{Hom}(1,A)$, and $\mu^*f=(1\otimes\rho_f)r_A=(l_f\otimes1)r_A$.
>
> **Proof.** By induction on $k$ with the Frobenius identity, $P_1\cdots P_{k-1}=\beta^{-(k-1)}\mu_k^*\mu_k$. The last two formulas follow from the same identity, as $(1\otimes\mu)(\mu^*\eta\otimes f)=\mu^*\mu(\eta\otimes f)$ and its mirror.
>
> **⟨2⟩2.** If $v=\mu_k^*f$ also satisfies $P_kv=v$, then $l_f=\rho_f$.
>
> **Proof.** $v=(1\otimes\mu_{k-1}^*\rho_f)r_A$. Moving the first strand to the end gives $v'=(\mu_{k-1}^*\rho_f\otimes1)r_A$, by a zigzag. Now $v'$ lies in the range of all open bonds, so $v'=\mu_k^*f'=(\mu_{k-1}^*l_{f'}\otimes1)r_A$. The map $g\mapsto(g\otimes1)r_A$ is injective and $\mu_{k-1}\mu_{k-1}^*$ is a nonzero scalar. So $\rho_f=l_{f'}$. Composing with $\eta$ gives $f=f'$.
>
> **⟨2⟩QED.** Simplicity gives $f\in\mathbb C\eta$. For $f=\eta$ both maps are $1_A$ and the computation runs backwards.

**⟨1⟩4.** $Cm^A=m^A$.

**Proof.** Place the coupon $Q_A$ at the vertices $i+j$ even of a torus with $2N$ strands and $2M$ layers, $N,M\ge2$. By ⟨1⟩2 one period is $\beta^{2N}\Pi_{2N}$, so the forward traces are $\beta^{2NM}m^A_z$. By PR10 T-A step 2 the quarter turn exchanges the periods and replaces the coupon by its turn, which is $Q_A$ again. The turned traces are $\beta^{2NM}m^A_w$. A52.1 (1) relates the two lists by $C$.

**⟨1⟩5.** The one-strand rotation $U$ of A1 is the identity on $\operatorname{ran}\Pi_{k+1}$. Hence $\theta_z=1$ if $m^A_z>0$.

**Proof.** Let $v\in\operatorname{ran}\Pi_k$. On strands $j,j+1$ it lies in the range of $\mu^*$, so $(\mu^*\otimes1)\mu^*=(1\otimes\mu^*)\mu^*$ gives $J_jv=J_{j+1}v$ for $1\le j<k$. The same identity for the pair $k,1$ across the seam reads $UJ_kv=J_1v$, because the new strand is last in $J_kv$ and first in $J_1v$. So $UJ_1v=J_1v$. By ⟨1⟩2 these vectors fill $\operatorname{ran}\Pi_{k+1}$. There $1=U^{k+1}=\theta_z$ by A1.

**⟨1⟩6.** For $x\in\operatorname{End}(A)$, $\mu_3(1\otimes x\otimes1)\mu_3^*=\beta^2\frac{\operatorname{Tr}x}{d_A}1_A$.

**Proof.** Put $E(x)=\mu(x\otimes1)\mu^*$ and $E'(x)=\mu(1\otimes x)\mu^*$. Frobenius and associativity give $E(x)\mu=\mu(E(x)\otimes1)$, so $E(x)=l_f$ with $f=E(x)\eta$. In the same way every $E'(y)$ is some $\rho_{f'}$. The left side is $E'(E(x))=E'(l_f)=E(\rho_f)$, by associativity. It is therefore of both forms $l$ and $\rho$, and composing with $\eta$ shows that both have the same $f''$. By simplicity it is a scalar. By ⟨1⟩1 the left partial trace of $\mu^*\mu$ is $\mu\mu^*=\beta$, and so is the right one. So $E$ and $E'$ multiply the trace by $\beta$.

**⟨1⟩QED.** The last claim follows from ⟨1⟩6, since $P_{i-1}P_i=\beta^{-2}\mu_3^*\mu_3$ on the strands $i-1,i,i+1$. The others are ⟨1⟩1–5.

**Output D(b), proposed. Open sets of failing chains.** Let $A$ be an algebra in $u$, $(Q_0,\kappa_0)\in\mathcal M_u$ and $Q_\mu=Q_0+\mu Q_A$. There is $\mu_0<\infty$ such that for every $\mu\ge\mu_0$ the chain of $(Q_\mu,\kappa_0)$ has, on all sufficiently large even $N$, exactly $m^A_z$ levels in each puncture $z$ within $O(e^{-\gamma N})$ of the common top, for some $\gamma>0$, and a positive unscaled gap above them. It fails the joint scaled gap of PR1. The points of $\mathcal M_u$ with this property contain a nonempty relatively open set that meets the strict cone. Moreover, with $T_0=S^{-1}(Q_0)$, for all $\mu>0$ and $N\ge2$, every unit vector $\psi$ of any puncture with $\langle\psi,D_N\psi\rangle\le K$ and every projection $q\le p_A$ in $\operatorname{End}(u)$,
$$
\frac1{2N}\sum_{i=1}^{2N}\Big|\langle\psi,q_i\psi\rangle-\frac{\operatorname{Tr}q}{d_A}\Big|\ \le\
3\Big[\frac{4}{\beta\mu}\Big(\|T_0\|+\|\kappa_0\|+\frac{K}{4N^2}\Big)\Big]^{1/2} .                    \tag{19}
$$

**⟨1⟩1.** On $2N\ge4$ strands the largest eigenvalue of $L_A=\sum_i(Q_A)_{i,i+1}$ in puncture $z$ is at most $2N\beta$. The eigenvalue $2N\beta$ has multiplicity $m^A_z$, and all others are at most $(2N-1)\beta$.

**Proof.** $L_A=\beta\sum_iP_i$ with commuting projections, by D(a).

**⟨1⟩2.** $m^A$ satisfies the finite conditions of PR66.1.

**Proof.** It is a nonnegative integer vector with $m^A_1=1$ and $Cm^A=m^A$, supported on labels of twist one, by D(a). PR66.2 gives the remaining condition.

**⟨1⟩3.** Let $\delta_0=\delta_0(C,m^A)$ be the threshold of PR66.1 and fix one allowed even $n$. For large $t$ the pair $(n,t)$ satisfies the certificate PR66 (2) for $L_A$ with error below $\delta_0/2$.

**Proof.** (R) holds at $(Q_A,0)$ by C(c). By ⟨1⟩1, $e^{-2N\beta T}F_z(N,T)\to m^A_z$ as $T\to\infty$, for $N\in\{n,2n\}$. Since $G=CF$, also $e^{-2N\beta T}G_1(N,T)\to(Cm^A)_1=1$. All three comparisons in (2) then have error tending to zero.

**⟨1⟩4.** For $\mu\ge\mu_0$ the chain of $(Q_\mu,\kappa_0)$ satisfies the certificate at $(n,t/\mu)$ with error below $\delta_0$.

**Proof.** The heat sums of $\mu^{-1}(Q_\mu,\kappa_0)$ converge in norm to $L_A$ at the two fixed sizes, because $S^{-1}$ is linear. The comparisons in (2) are continuous functions of finitely many finite matrices with positive denominators. Replacing the heat sum by its multiple by $\mu$ divides the time by $\mu$. The schedule and the threshold do not depend on $\mu$.

**⟨1⟩5.** For $\mu\ge\mu_0$ the stated band and gap hold, and the joint scaled gap fails.

**Proof.** (R) holds by C(c). Apply PR66.1 with ⟨1⟩2 and ⟨1⟩4, and then PR66.1 ⟨1⟩8. There $\sum_zd_zm^A_z=\mathcal D>1=m^A_1$ gives a nonunit $z$ with $m^A_z\ge1$, whose lowest scaled energy tends to zero.

**⟨1⟩6.** (19) holds.

**Proof.** Write $L=\mu L_A+L_0$. Then $\|L_0\|\le2N(\|T_0\|+\|\kappa_0\|)$ and $\Lambda\ge2N\beta\mu-\|L_0\|$. With $x_i=\langle1-P_i\rangle$ this gives $\beta\mu\sum_ix_i\le K/N+2\|L_0\|$, so the average of $x_i$ is at most $\bar x=\frac{2}{\beta\mu}(\|T_0\|+\|\kappa_0\|+\frac K{4N^2})$. Let $P=P_{i-1}P_i$. By D(a) ⟨1⟩6, $Pq_iP=\frac{\operatorname{Tr}q}{d_A}P$. Hence the $i$th term of (19) is at most $3\|(1-P)\psi\|\le3(x_{i-1}+x_i)^{1/2}$. Average and use the Cauchy–Schwarz inequality to get $3(2\bar x)^{1/2}$.

**⟨1⟩QED.** The certified set is relatively open in $\mathcal M_u$ by PR66.3 ⟨1⟩1. With $Q_0>0$ the points of ⟨1⟩5 lie in the strict cone, where C(a)–(d) apply.

**Output D(c), proposed. Strict points outside every massive certificate.** Let $A_1,A_2$ be algebras in $u$ with $m^{A_1}\ne m^{A_2}$ and let $(Q_0,\kappa_0)$ lie in the strict cone. For all large $\mu$ there is $0<s<1$ such that the strict point $(Q_0+\mu(1-s)Q_{A_1}+\mu sQ_{A_2},\kappa_0)$ fails PR66 (2) at every allowed size and every time, for every admissible rank vector $m$ and every error below $\delta_0(m)$.

**⟨1⟩QED.** The data in (13) depend linearly on $(Q,\kappa)$ and satisfy (R) on the whole segment, by C(c). The endpoints are certified with different vectors, by D(b). Apply PR66.3.

The rank $m^A_z$ is the multiplicity of $z$ in the full centre of $A$. I state this only for orientation. With it, [HJ29 §4](../../haagerup-extensions.md) lists three distinct vectors for the Haagerup input. The Fibonacci category has only one admissible vector.

**Meaning.** Fix any property that holds on the whole strict cone. It cannot imply PR1. This covers a simple joint unit ground at every size, the two-cut sum of squares (10), the uniform local probabilities (12) and the energy bound (14). For $A=1$ the failing chains include the explicit members (15) with branching and large $\mu$, so the positive densities (17) and the activity bound (18) do not help either.

One could object that a large vacancy reward simply empties the chain. That is not the reason for the failure. Take $A=X\bar X$ with $X=1\oplus a$ and $a$ a nonunit simple, which is possible for every nontrivial $\mathcal C$. By (19) the nonunit charges then have density as close as one likes to $1-2/d_A\ge\frac12$, and the dominant term is the coherent sum over all split and fuse histories of $A$. That term has exact refinement maps (D(a) ⟨1⟩2), and the chain is massive.

So neither density, nor branching, nor perfect interference of the histories forces conformal dynamics. The question in the title, read as an implication, has the answer *no* in every nontrivial unitary fusion category. What remains is a selection problem inside the cone. The passing chains of E(a) suggest looking where two incompatible coherent patterns compete.

## 6. Theorem E. The canonical balanced rule, and where it stops

**The rule.** Let $X$ be an object of $\mathcal C$, or an arrow in a finite unitary resolution of $\mathcal C$ as in [A47 §1](../../torus-words.md), such that $X\bar X$ generates $\mathcal C$. Take $A=X\bar X$ both as site $Y\ni1$ and as strand $u$, with $\mu=1_X\otimes R_X^*\otimes1_{\bar X}$ and $\eta=\bar R_X$, and put
$$
h^X=-\mu^*\mu-\tfrac12\big(\eta\eta^*\otimes1+1\otimes\eta\eta^*\big),\qquad \mu\mu^*=d_X1_A,\quad\eta^*\eta=d_X .                 \tag{20}
$$
This is an explicit finite rule for every input. For instance, $X$ can be the sum of all simples. By D(a), and since $(1\otimes\eta^*)r_A=\eta$ makes $\eta\eta^*$ invariant under the transpose, the ring sum of $-h^X$ is (9) at the point $(\mu^*\mu,\eta\eta^*)$ of $\mathcal M_A$. The bond adds all split and fuse histories in phase. The one-strand term rewards the vacancy, with the weight that the same algebra provides. If $A=1\oplus V$ with $1\not\subset V$ and vacancy projection $p$, then
$$
\eta\eta^*=d_X\,p,\qquad \mu^*\mu=d_X^{-1}\big(rr^*+WW^*\big),\quad W=\lambda+\rho+m_A,\quad m_A^*m_A=(d_A-2)1_V .             \tag{21}
$$
So this chain creates pairs, hops both ways and, as soon as $d_A=d_X^2>2$, splits and fuses. All relative amplitudes are fixed by associativity. For (21), restrict $\mu^*$ to $1$ and to $V$, use the unit law on the blocks $V1$ and $1V$, and compare $\mu\mu^*=d_X$ on $V$. For $V=x$ simple this is [H13.2](../../two-edges.md).

**E(a). The recorded case $1<d_X<2$.** Here (20) is the interaction of [R63](../../uniform-conformal.md). [PR1 §5](../principle.md) records the conclusions of PR1 for it on joint subsequences, under the inputs listed in R63. Fibonacci with $Y=1\oplus\tau$ and half-$E_8$ with $Y=1\oplus x$ are examples with branching. I add no claim here, only the reading as a mobile chain.

**Output E(b), proposed. The rule fails above index four, for every input.** Let $d_X>2$. There are a number $f$ depending only on $d_X$, and $\gamma,c_0>0$, such that on all sufficiently large rings of $N$ cells the ring sum $L$ of $-h^X$ has, in each puncture $z$, exactly $\dim\operatorname{Hom}(Fz,1)+m^A_z$ eigenvalues within $O(e^{-\gamma N})$ of $2Nf$. All others are at most $2Nf-c_0$. Two of the former lie in the unit puncture. So the joint scaled gap of PR1 fails on every unbounded schedule.

**⟨1⟩1.** There is a finite connected simple bipartite graph with Perron value $\delta=d_X$.

**Proof.** Join simple objects $a,b$ of the two colours by $\dim\operatorname{Hom}(b,aX)$ edges. For $X\in\mathcal C$ the colours are two copies of $\operatorname{Irr}\mathcal C$. The dimensions form a positive eigenvector of the adjacency matrix with eigenvalue $\delta$. Let $k$ be at least the largest number of parallel edges. Replace each vertex by its product with $\mathbb Z_k$, and lift the $s$th of the parallel edges between $a$ and $b$, $0\le s<k$, to the edges from $(a,i)$ to $(b,i+s)$, $i\in\mathbb Z_k$. No two lifts are parallel. The lifted vector is positive with the same eigenvalue. Take one connected component.

**⟨1⟩2.** Expand $e^{TL}$ in ordered words of cups on the $M=2N$ fine strands $X\bar XX\bar X\cdots$ and close time. Let $l$ and $e$ count contractible and essential loops. Give each word its coefficient times $\delta^{l+e}$ and divide by $e^{TMf}$. Then the words with $e>0$ have exponentially small total, and each of the two exterior colours at $e=0$ has total $1+O(e^{-\gamma M})$, uniformly for $T/M$ in a compact subset of $(0,\infty)$.

**Proof.** This is [PR24.1](../cup-cylinders.md). Its graph is supplied by ⟨1⟩1, and its output involves only $\delta$.

**⟨1⟩3.** In puncture $z$ a word with $e=0$ has trace $\delta^l\dim\operatorname{Hom}(Fz,1)$ for one exterior colour and $\delta^lm^A_z$ for the other. A word with $e>0$ has trace at most $C\delta^{l+e}$ in modulus, with $C$ independent of the word and of the size.

**Proof.** This is PR24.2 ⟨1⟩1–2. Those steps use only A47, which holds for every arrow of dimension above one, simple or not. The second multiplicity there is the rank of the product of the projections $d_X^{-1}(\mu^*\mu)_{i,i+1}$, and this is $m^A_z$ by definition.

**⟨1⟩4.** $e^{-TMf}\operatorname{Tr}_{K_{z,N}}e^{TL}=\dim\operatorname{Hom}(Fz,1)+m^A_z+O(e^{-\gamma M})$ on the same range of $T$.

**Proof.** Sum ⟨1⟩3 with the weights of ⟨1⟩2.

**⟨1⟩QED.** PR24.2 ⟨1⟩QED compares the times $M,2M,3M$ and turns ⟨1⟩4 into the stated count and gap. For $z=1$ the count is $1+m^A_1=2$ by D(a) ⟨1⟩3, which replaces the simplicity of the half cell assumed in PR24. The two unit levels differ by $O(e^{-\gamma M})$, and $N$ times this tends to zero.

**Output E(c), proposed. Every other vacancy weight fails.** Let $d_X>1$ and $x\ge0$, and let $h^X_x$ be (20) with $x\,\eta\eta^*$ in place of $\eta\eta^*$. This is the point $(\mu^*\mu,x\,\eta\eta^*)$ of $\mathcal M_A$. Write $D_{z,N}$ for its scaled energy in the puncture $z$. For $x\ne1$ and every $b>0$,
$$
\lim_{N\to\infty}\frac{\operatorname{Tr}e^{-bD_{z,N}}}{\operatorname{Tr}e^{-bD_{1,N}}}=
\begin{cases}\dim\operatorname{Hom}(Fz,1),&x>1,\\ m^A_z,&0\le x<1.\end{cases}                              \tag{22}
$$
Hence for $x\ne1$ the chain fails the first PR1 condition on every unbounded schedule. With E(b), every $x\ge0$ fails when $d_X>2$.

**External inputs.**

- (i) Duminil-Copin, Raoufi and Tassion, [Theorem 1.1, p. 2](https://arxiv.org/pdf/1705.03104#page=2). Take a monotonic probability on $\{0,1\}^E$ with $E$ finite, an increasing $f$ with values in $[0,1]$ and a decision tree. Then $\operatorname{Var}(f)\le\sum_e\delta_e\operatorname{Cov}(f,\omega_e)$, where $\delta_e$ is the probability that $e$ is queried before $f$ is determined. Random-cluster laws with cluster weight at least one are monotonic.
- (ii) Duminil-Copin, Li and Manolescu, [Theorem 1.5, p. 8](https://arxiv.org/pdf/1711.02338#page=8), already an input of A33 and A40. Take the quantum random-cluster model on $\mathbb Z\times\mathbb R$ with cluster weight $Q\ge1$, and let the bridge rate be less than $Q$ times the cut rate. Then the free and wired infinite-volume laws coincide, and two points $s,s'$ are connected with probability at most $e^{-c|s-s'|}$.

**⟨1⟩1.** *Random-cluster form.* Let $\delta=d_X$ and $Q=\delta^2$. For $x>0$ let $\phi_{x,N,T}$ be the random-cluster law with cluster weight $Q$ on $N$ circles of length $T$ in cyclic order, with cuts at rate $x/\delta$ on the circles and bridges at rate $\delta$ between neighbours. Let $p_r$ be the probability that the open set has rank $r$ in the homology of the torus. Then
$$
\operatorname{Tr}_{K_{z,N}}e^{TL}=Z\,\big[\,p_0\dim\operatorname{Hom}(Fz,1)+Q^{-1}p_2\,m^A_z+O(p_1)\,\big],
$$
where $Z>0$ does not depend on $z$ and the bound is uniform in $N$ and $T$.

**Proof.** In a word let $n_o$ count the factors $\eta\eta^*$, which are the cuts, and $n_e$ the factors $\mu^*\mu$, which are the bridges. Let $k$ count clusters after time is closed. By PR24.2 ⟨1⟩1, $e>0$ exactly at rank one, and $l+e=2k-2g-n_o+n_e$ with $g=1$ at rank two and $g=0$ otherwise. So the random-cluster density $(x/\delta)^{n_o}\delta^{n_e}Q^k$ equals $x^{n_o}\delta^{l+e}$, times $Q$ at rank two. Insert ⟨1⟩3 of E(b), which holds for every $d_X>1$.

**⟨1⟩2.** *The balanced point.* Let $\mathcal E$ be the event that the rank is at least one. For every compact subset of $(0,\infty)$ there is $\epsilon_0>0$ with $\phi_{1,N,T}(\mathcal E)\le1-\epsilon_0$ for all large $N$ and all $T/N$ in that subset.

> **⟨2⟩1.** This holds for $d_X>2$, for every $\epsilon_0<1/(1+Q)$.
>
> **Proof.** By ⟨1⟩2 of E(b) the loop weights at ranks $0,1,2$ have normalised totals $1,0,1$, up to exponentially small errors. By ⟨1⟩1 the random-cluster weights have totals $1,0,Q$.
>
> **⟨2⟩2.** This holds for $1<d_X\le2$.
>
> **Proof.** If the dual open set has rank two, the open set has rank zero. By A93.2 the crossing input (R) of A44 holds here, for both colours and both directions. As in A44.2 ⟨1⟩1, a cyclic chain of overlapping dual crossings of buffered boxes contains a dual circuit around space. The same chain with the two axes exchanged contains one around time. Their number is bounded for $T/N$ in the compact subset. By A44.1 they occur together with probability at least the product of their uniform lower bounds. The two circuits intersect, so the dual open set then has rank two.
>
> **⟨2⟩QED.** These are all cases.

**⟨1⟩3.** *Subcritical boxes.* Let $x>1$. For $1\le y\le x$ use the cut rate $\sqrt{xy}/\delta$ and the bridge rate $\delta\sqrt{x/y}$. Let $\theta_{K,R}(y)$ be the probability, in the wired law on the box $[-R,R]^2$, that the origin is connected to the boundary of $[-K,K]^2$. It is nonincreasing in $y$, and $\lim_{K\to\infty}\lim_{R\to\infty}\theta_{K,R}(y)=0$ for $y>1$.

**Proof.** As $y$ grows, cuts become more frequent and bridges less frequent. This gives the monotonicity. The ratio of the rates is $Q/y<Q$, so (ii) applies to the inner limit. The boundary of $[-K,K]^2$ consists of $2(2K+1)$ points at the extreme times and of $4K$ unit time intervals on the extreme columns. Cuts are dominated by a Poisson process, so such an interval is uncut with probability at least some $q_0>0$. This event and the event that the origin is connected to the interval are increasing, hence positively correlated. Together they connect the origin to an end of the interval. So an interval is reached with probability at most $q_0^{-1}e^{-cK}$, and the total is $O(Ke^{-cK})$.

**⟨1⟩4.** For $x>1$ and $b>0$, $\phi_{x,N,bN}(\mathcal E)\to0$.

> **⟨2⟩1.** Let $\phi^y$, $1\le y\le x$, be the law on $N$ circles of length $T=bN$ with the rates of ⟨1⟩3. Then $\phi^x=\phi_{x,N,T}$, and $\phi^1$ is $\phi_{1,N,\sqrt xT}$ with time rescaled. On a time mesh of width $\epsilon\le1$,
> $$
> -y\frac{d}{dy}\phi^y(\mathcal E)\ \ge\ \frac12\sum_e\operatorname{Cov}_{\phi^y}(1_{\mathcal E},\omega_e) .
> $$
>
> **Proof.** On the mesh a vertical edge has odds $1/(e^{a\epsilon}-1)$ and a horizontal edge has odds $e^{a'\epsilon}-1$, where $a$ is the cut rate and $a'$ the bridge rate. Under $y\,d/dy$ the logarithms of both change at a rate of at most $-\frac12$, since $u/(1-e^{-u})\ge1$ for $u>0$. The derivative of $\phi^y(\mathcal E)$ is the sum over the edges of these rates times the covariances. The covariances are nonnegative, because $\mathcal E$ is increasing.
>
> **⟨2⟩2.** Choose a circle and a mesh time uniformly at random and let $\Sigma$ be the union of the circle and the time slice. Starting from $\Sigma$, query all edges that have an end in a cluster meeting $\Sigma$. This determines $\mathcal E$. For integers $K<R<\frac12\min(N,T)$ each edge is queried with probability at most
> $$
> \chi(y)=2\Big[(2K+1)\Big(\frac1N+\frac1T\Big)+\theta^{\epsilon}_{K,R}(y)\Big],
> $$
> where $\theta^\epsilon$ is $\theta$ on the mesh.
>
> **Proof.** The complement of $\Sigma$ in the torus is a disk. So every essential closed path in the open set meets $\Sigma$ and lies in a queried cluster. A queried edge has an end $s$ that is connected to $\Sigma$. Either $\Sigma$ meets the box of half-width $K$ about $s$, or $s$ is connected to the boundary of that box. The first event has probability at most $(2K+1)(\frac1N+\frac1T)$. For the second, the wired law on the box of half-width $R$ dominates the torus law inside it, by A32.1 ⟨1⟩2 ⟨2⟩1.
>
> **⟨2⟩QED.** Average (i) over $\Sigma$, with $f=1_{\mathcal E}$. With ⟨2⟩1–2 and the monotonicity of $\theta^\epsilon$ this gives $-y\frac{d}{dy}\log\frac{\phi^y(\mathcal E)}{1-\phi^y(\mathcal E)}\ge\frac1{2\chi(y_0)}$ for $1<y_0\le y\le x$. Integrate from $y_0$ to $x$ and use $\phi^{y_0}(\mathcal E)\le\phi^1(\mathcal E)$. Let $\epsilon\to0$ at fixed $N$, as in A40.2 ⟨1⟩1 ⟨2⟩2, and then $N\to\infty$. By ⟨1⟩2 for the aspect $\sqrt x\,b$,
> $$
> \limsup_{N\to\infty}\frac{\phi_{x,N,bN}(\mathcal E)}{1-\phi_{x,N,bN}(\mathcal E)}\ \le\ \frac{1-\epsilon_0}{\epsilon_0}\Big(\frac{y_0}x\Big)^{1/(4\theta_{K,R}(y_0))} .
> $$
> Let $R\to\infty$ and then $K\to\infty$. By ⟨1⟩3 the right side tends to zero.

**⟨1⟩5.** Equation (22) holds.

**Proof.** Put $T=bN$, so that $\operatorname{Tr}e^{-bD_{z,N}}$ is $\operatorname{Tr}_{K_{z,N}}e^{TL}$ up to a factor common to all $z$. For $x>1$ use ⟨1⟩4 in ⟨1⟩1, for $z$ and for the unit, where $\dim\operatorname{Hom}(F1,1)=1$. For $0<x<1$ translate every event by one fine strand. By PR24.1 ⟨1⟩QED this bijection of words preserves $l$ and $e$ and exchanges the two exterior colours, so it exchanges ranks zero and two. It also exchanges $n_o$ and $n_e$. For a word of length $j=n_o+n_e$ one has $x^{n_e}T^j=x^{-n_o}(xT)^j$. Hence the loop weights at $(x,T)$ go to those at $(1/x,xT)$. Loop weights and random-cluster weights differ by factors in $[1,Q]$. So ⟨1⟩4 at $1/x$ gives $p_2\to1$ at $x$, and ⟨1⟩1 with $m^A_1=1$ gives the limit. For $x=0$ the bonds commute, by D(a). The part of $K_{z,N}$ on which exactly $k\ge1$ of the $P_i$ vanish has weight $e^{-bN\delta k}$ relative to the top, and its dimension is at most $\binom Nk\dim\operatorname{Hom}(Fz,A^k)$. So the traces tend to $m^A_z$.

**⟨1⟩QED.** By ⟨1⟩1 of B(a) and ⟨1⟩5 of D(b), $\sum_zd_z\dim\operatorname{Hom}(Fz,1)=\mathcal D=\sum_zd_zm^A_z$. As $\mathcal D>1$ and the unit contributes one, the limit in (22) is at least one for some nonunit $z$. **Suppose** the first PR1 condition holds on an unbounded schedule, with gap $g$ and heat constant $C$. For $b>1$ the numerator in (22) is at most $e^{-(b-1)g}\operatorname{Tr}e^{-D_{z,N}}\le e^{C-(b-1)g}$, and the denominator is at least one. For large $b$ this contradicts (22). For $d_X>2$ and $x=1$ use E(b).

**Meaning.** The vacancy pattern and the algebra pattern of §5 have equal weight at $x=1$. Any other weight $x\ge0$ of the vacancy selects one of them. At $x=1$ they merge into one critical chain below index four, and above it they coexist. So the mechanism asked for in the title does exist in a canonical form, and it is stopped by the dimension of its own algebra. On this line PR1 can hold only at $x=1$ with $d_X\le2$, and the point $d_X=2$ is not decided here. For all other inputs a rule has to leave the algebra generated by the two cup patterns, for instance by changing the amplitude of $m_A$ against $\lambda+\rho$ in $W$.

For the Haagerup category $\mathcal H_3$ every choice of $X$ fails, at every $x\ge0$. A generating $A=X\bar X$ must contain a noninvertible simple, and these have dimension $(3+\sqrt{13})/2$. So $d_A\ge1+\frac{3+\sqrt{13}}2>4$. §8 states what is then missing.

## 7. How the clock mechanism is replaced

This section interprets §§2–6. It contains no further claims.

| Clock | Mobile categorical chain | Status |
|---|---|---|
| Energy is a sum of squares $\|v-Du\|^2$ along time, with an exact common zero | Impossible in a passing limit | A(a), A(b) |
| Coherence of one amplitude carried along the ring | Coherence in the turned bond $1+WW^*$. $W$ adds *particle left*, *particle right* and *split pair* with fixed relative phases | C(e) |
| Exact refinement maps, coherence across scales | The adjoint multiplication $\mu^*$ refines the fully coherent pattern exactly. Alone, that pattern is massive | D(a), D(b) |
| Zero energy of the coherent state | Positivity $D_N(t)\ge-O(1)$ for every slowly varying local weight $t$ | PR10 T-B, A(c) |
| One transport equation per link | $D_b(F)=\sigma_b(F)W_b-W_bF$ at two cuts. This has the form $v-Du$, but the transport $W_b$ is dressed by the ground matrix of half the ring | C(a) (10) |
| Exact gap of a selector | Follows if $\sum_b\tau(D_b(F)^*D_b(F))\ge\frac{2g}N\tau(F^*F)$ for all $F$ with $\tau(F)=0$ on the joint half-ring algebra | open, (23) |

The interference between split and fuse histories is visible in (16). The hopping $\alpha^2$, the splitting and fusion amplitudes $\alpha m$ and the exchange $S^{-1}(mm^*)$ all come from the one square $WW^*$, so their relative phases are fixed by it. At the canonical point (20) associativity fixes the moduli as well, and Theorem E tells when the result is critical and when it is not.

## 8. Conjecture, reduction and exact gap

**Conjecture (open).** For every nontrivial unitary fusion category $\mathcal C$ there are an allowed strand $u=1\oplus V$ as in §4.1 and one point $(Q,\kappa)\in\mathcal M_u$ such that the chain (9) passes (U), (S) or (H), (O) and (V) of PR68 on all sufficiently large even cell numbers. If $\operatorname{Hom}(V,VV)\ne0$ the point can be chosen with a nonzero branching block.

**Output R, proposed.** The conjecture implies PR0, with the cell $Y=uu$, the density of C(c) and $q=2$.

**⟨1⟩1.** The chain satisfies the four PR1 conditions with one ground subtraction $-\Lambda$ and one speed $v=\frac13\lim\sqrt{J_n/Q_n}$ for all punctures.

**Proof.** C(d) and PR68.1 (1).

**⟨1⟩QED.** PR1 §2 gives the two nets, products, time, the indices, the sectors $Z(\mathcal C)$ and the oriented inclusion on common subsequences. This is the conclusion required by PR0.

**What is missing, exactly.**

1. *A rule for the point.* The site, the cone and the branching blocks come from finite data. So does the canonical point (20), but by Theorem E it can pass only for $d_X\le2$, and no other weight $x\ge0$ of its vacancy reward passes for any $X$. Beyond index four the point must leave the algebra of the two cup patterns. The ratio of $\alpha$ to the size of $m$, the pair reward $\mu$ and the weights $\kappa$ on the nonunit labels are the first free parameters. I have no rule for them, and Theorem D shows that they matter.
2. *The scaled joint gap.* C(a) gives $\Lambda-\lambda>0$ at each size and no rate. By (10) a joint scaled gap of at least $g$ means exactly that every eigenmatrix other than the ground satisfies
$$
\sum_{b=L,R}\tau\big(D_b(F)^*D_b(F)\big)\ \ge\ \frac{2g}N\,\tau(F^*F),                                      \tag{23}
$$
   uniformly in $N$ and in all charged blocks. It is sufficient to prove (23) for all $F$ with $\tau(F)=0$. I have no lower bound of this order at any point for a general input.
3. *Preparation, order and one speed.* (12) controls words of length up to about $\log\log N/\log8$. Tests (S), (H) and (O) concern lengths $\epsilon N$. For (V) the bound PR34.1 on the static response is one-sided, and I have no lower bound.

| PR1 condition | Proved here on the strict cone, for every $\mathcal C$ | Missing |
|---|---|---|
| 1, spectral control | Simple joint unit ground at each $N\ge3$, common subtraction | Uniform joint gap, heat growth, bounded lowest energies. All follow from (U), (S) or (H), (O), (V) |
| 2, local preparation | (12), for words of length up to order $\log\log N$ | (S) or (H) |
| 3, energy regularity | (14), complete | nothing |
| 4, one speed | Upper bound on the static response, PR34.1 | (V) |

So the full statement is **not proved**. The reduction is not a proof.

**The conjecture is not vacuous.** For untwisted $\mathrm{Vec}_{\mathbb Z_2}$ take the smaller strand $u=1\oplus\psi$, $Q=(\lambda+\rho)(\lambda+\rho)^*$ and $\kappa=Z$, the grade sign. Then $T=X\otimes X$ and (13) gives $A=X\otimes X$, $B=X\otimes X+Z\otimes1+1\otimes Z$. The density is the nearest-neighbour stencil of [PR95 (11)](../refinement-energy.md), which passes all four conditions by PR95.5. There $Q$ is singular, so this point lies on the boundary of the cone. With branching, the recorded chains of E(a) are points of the closed cones $\mathcal M_A$, read there with the cell $A$ instead of $AA$. By PR70 the recorded closure moves do not carry these classes to Haagerup-type inputs.

**How strong PR0 is.** By PR1, a proof of PR0 for every $\mathcal C$ would give for every $\mathcal C$ a conformal net on the cylinder whose sectors are $Z(\mathcal C)$. This is a two-ray form of the statement that every unitary Drinfeld centre comes from conformal field theory (Bischoff, Conjecture 1.2 in arXiv:1506.02606). I found no general proof of that statement. Any complete argument for PR0 must contain one.

## 9. Tests that can refute a candidate

Each line is a necessary condition for a chain under (R) that passes PR1. A violation at the stated order refutes the candidate.

| Quantity | Requirement | Source |
|---|---|---|
| Positivity defect of any splitting into words of length at most $(1-\delta)n$ | bounded below in scaled units | A(b) |
| Lower edge of $h_j-e_n/n$ on the unit ring | at most $-v(\sqrt{1+(c_++c_-)/8}-1)\,n^{-2}(1-o(1))$ | A(d) |
| Charges | $c_++c_-\le12\pi^2\lVert A\rVert/v$ | A(e) |
| Distance per cell to unitary copies of inert sums | at least $\sigma^2/8C$ | B |
| Certificate PR66 (2), any admissible $m$, any allowed size and time | never met with error below $\delta_0(C,m)$ | PR66.1 ⟨1⟩8 |
| $\beta_n=n(\Lambda_n-nf)$, the scaled finite-size part of the top | $\liminf_n\beta_n>0$ | below |

The traps named in the assignment enter as follows. Transport that can be gauged away is covered by the arbitrary $V_n$ in B. Inert fusion entropy is covered by (8). A single moving head has zero density, and by (12) no state of bounded scaled energy looks like that on the strict cone. Degenerate charged sectors occur, by D and E(c), and coexisting unit vacua, by E(b). Both violate (U) or the joint gap. Hidden phases are tested by (O), and unequal speeds only by (V).

**The last line.** Let $H_n(b)=\sum_zd_z\operatorname{Tr}e^{-bD_{z,n}}$, under (R) on even $n$.

**⟨1⟩1.** $H_n(b)\ge\mathcal De^{-b\beta_n}$ for every $b>0$.

**Proof.** PR56.1 ⟨1⟩2 ⟨2⟩1 gives $G_1(n',T)\le G_1(n,T)^{n'/n}$ for even $n'\ge n$. Here $G_1=W/\mathcal D$ and $W(n',T)\ge e^{T\Lambda_{n'}}$. Take the $n'$-th root and let $n'\to\infty$ to get $e^{Tf}\le(W(n,T)/\mathcal D)^{1/n}$. Put $T=bn$ and divide by $e^{T\Lambda_n}$.

**⟨1⟩QED.** Under spectral control with $\mathcal D>1$, $\limsup_nH_n(b)\to1$ as $b\to\infty$. If $\beta_n\to0$ on a subsequence, ⟨1⟩1 gives $\liminf H_n(b)\ge\mathcal D>1$ there for every $b$, a contradiction. The inequality is due to PR56.

## 10. Routes that failed

These are records of attempts. None is a claim.

- **Exact local squares with a common zero.** Excluded by A(b) for one fixed finite-range density.
- **Moves from solved chains.** Functors, Morita changes, products, permutations and gradings are already in the register. By PR70 they do not reach Haagerup, Asaeda–Haagerup, 2221 or extended Haagerup from the recorded seeds.
- **A path between two massive phases.** D(c) puts an uncertified strict point on such a path when the strand contains algebras with different rank vectors. The Fibonacci category has only one admissible vector, so this does not cover every input. The uncertified point can also be coexistence, by PR66.5.
- **A threshold rule**, such as the first $\mu$ at which (U) or the certificate fails. On the line of E(c) the threshold is $x=1$. For $d_X>2$ two phases coexist there, and the chain fails by E(b). So such a rule cannot work in general.
- **The canonical balanced rule (20) for every input.** It stays in a Temperley–Lieb algebra of loop value $d_X$. Theorem E(b) refutes it for $d_X>2$, and E(c) refutes every other weight $x\ge0$ of the vacancy, for every $X$.
- **Translation constraints.** One-strand translation does not force a closing gap once $\operatorname{Hom}(u,uu)\ne0$, since the vacancy phase of D respects it.
- **An explicit constant in A(b).** Lattice divergences obstruct the argument of A(d) for arbitrary splittings.
- **A lower bound $e^{-Ck^2}$ or $e^{-Ck}$ in (12).** I have only a sketch for discrete-time gates, with constants that blow up in the Hamiltonian limit.

## 11. Scope, references and what was checked

**Relation to the studies named in the assignment.**

| Study | Relation |
|---|---|
| L7, L14, L90–93 | Their exact common zeros are the structure that A(b) excludes for one fixed finite-range critical density |
| L41 | Polynomial strength and logarithmic range, so outside the hypotheses of A |
| W11, W74 | Moving particles whose energy ignores part of the fusion data. B measures the distance from such models. No result of W11 or W74 is used |
| PR77, PR80 | Passing two-graded inputs. Consistent with A and B, and not reached by the cone rule |
| PR99, PR104–PR106 | Finite-size facts about Fibonacci blocks and one Haagerup bond. Not used |
| PR100–PR102 | Nonbranching mobile chains fail at large loop value. D and E(b) show that branching, even with fully coherent amplitudes, does not repair this by itself |
| H12, H13, R63, PR1 §5 | The cup chains with $1<d_X<2$. E(a) rereads them as mobile branching chains on $1\oplus V$ and adds no claim |
| PR22–PR24 | Two unit levels for a simple half cell with a simple graph of Perron value above two. E(b) removes both hypotheses, and E(c) treats unequal weights of the two cup patterns |
| A33, A35, A40, A44, A93 | Strips at unequal weights and crossings at equal weights. E(c) uses the same external input on the closed ring, in every puncture |
| PR66.4 | One solvable seed with the vector $\dim\operatorname{Hom}(Fz,1)$. D(a) gives a one-strand-periodic seed for every simple algebra in the strand |
| PR103, PR107 | C(a) and C(b) extend the strictness and the local bound from three tests, or one ball, to generic reflected chains and to the strict cone |

**Points for a referee.**

1. A(a) ⟨1⟩5 uses V4 (4) for the neutral words of each arc, and ⟨1⟩3 uses the exponential rate inside the proof of L83.2.
2. C(a) applies PR103.1 ⟨1⟩1–2 and ⟨1⟩QED to rings whose open bonds may differ from the cut bonds and may include one-strand terms. PR103 states them for one repeated bond. The affine determinant in ⟨1⟩3 ⟨2⟩2 and the two-step crossing argument in ⟨1⟩7 replace its other two tests and the unit summand.
3. The constants of C(b) should be recomputed.
4. D(a) ⟨1⟩2 and ⟨1⟩5 move splitting maps across the seam, by the rectangular form of A1 item 2 in A47.1 ⟨1⟩2 ⟨2⟩2. D(a) ⟨1⟩4 uses the checkerboard geometry of PR10 T-A step 2 with the coupon $Q_A$.
5. D(b) uses one schedule for all $\mu$. PR10 T-A says *sufficiently large even $n$*. The PR66 review reads this restriction as independent of the bonds, the time and the mesh. I agree from its proof.
6. E(b) transfers PR24 to every object with $d_X>2$. The two changes are the covering graph in ⟨1⟩1 and D(a) ⟨1⟩3 in place of a simple half cell.
7. E(c) applies the decision-tree inequality on a time mesh of the torus and passes to the limit. Its start is a bound at $x=1$, from PR24.1 for $d_X>2$ and from crossings in both directions for $d_X\le2$. The paper behind input (ii) says that it omits some details of its proof for cluster weight above four, which is the case $d_X>2$.
8. $\mu_0$, $\epsilon_0$ and $\epsilon_\delta$ are not explicit.

**External references.**

- H. Duminil-Copin, A. Raoufi, V. Tassion, *Sharp phase transition for the random-cluster and Potts models via decision trees*, [arXiv:1705.03104](https://arxiv.org/abs/1705.03104), Theorem 1.1. I read the statement and the algorithm in its §3. E(c) depends on it.
- H. Duminil-Copin, J.-H. Li, I. Manolescu, *Universality for the random-cluster model on isoradial graphs*, [arXiv:1711.02338](https://arxiv.org/abs/1711.02338), Theorem 1.5. I read the statement and the parts of §§4.3 and 5 that lead to it. E(c) depends on it.
- M. Bischoff, *A remark on CFT realization of quantum doubles of subfactors. Case index < 4*, [arXiv:1506.02606](https://arxiv.org/abs/1506.02606), Conjecture 1.2. I checked its text.
- H. Epstein, V. Glaser, A. Jaffe, Il Nuovo Cimento 36 (1965) 1016–1022, [doi:10.1007/bf02749799](https://doi.org/10.1007/bf02749799). Bibliographic data only. No step depends on it.
- D. Gosset, E. Mozgunov, [arXiv:1512.00088](https://arxiv.org/abs/1512.00088), and M. Lemm, A. Lucia, [arXiv:2409.09685](https://arxiv.org/abs/2409.09685), on the $n^{-2}$ scale for frustration-free models. Search summaries only. No step depends on them.
- For Haagerup, recent preprints announce realisations of the double at $c=8$. I read abstracts only and did not review them: [arXiv:2610.14441](https://arxiv.org/abs/2610.14441), [2610.13933](https://arxiv.org/abs/2610.13933), [2611.03560](https://arxiv.org/abs/2611.03560), [2611.04778](https://arxiv.org/abs/2611.04778). They concern the continuum theory. No step depends on them.

**Checked.** All proofs above were rederived by hand in the stated conventions, and the cited register statements were reread at ec61d4b. The bound A(e) was compared with the recorded Fibonacci cup values, $1.4\le12.8$ with $\|A\|=1$ and $v=5\pi\sin(\pi/5)$. For $X=\sigma$ of the Ising category, E(c) is the transverse Ising ring with field $x$, and the two vectors in (22) are its known degeneracies, as in PR66.5 (9).

**Submission scope.** The author used no numerical experiments. For the later independent verdict and its qualifications, see [PR123](astra-opus-check.md).
