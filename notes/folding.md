# Why three taps fail

*Reading note, 14 December 2026*

How can two ways of sharing energy between neighbouring cells give the same Hamiltonian and different answers for the central charge?

Take the simplest symmetric choice. Give each cell one fine bond and half of each neighbouring bond. The weights are $(1,2,1)/2$. In an exact ground state invariant under one fine step, two spectral weights then obey
$$0\le F_2\le28F_1.$$
For a conformal vacuum we want $F_1\to0$ and $F_2\to2c$. So this prescription fails at every nonzero $c$. The inequality holds on each finite ring of at least three cells.

## The setting

On a ring of $2N$ fine bonds take self-adjoint $U_r$, uniformly bounded, that commute unless they are neighbours. For real $a\ne0$ put $S=a\sum_rU_r$. A real Laurent polynomial $W(t)=\sum_lw_lt^l$ with $W(1)=2$ and $W(-1)=0$ defines the cell density
$$h_j=a\sum_lw_lU_{2j+l},$$
whose sum over $j$ is $S$. The symmetric three-tap choice is
$$W(t)=t^{-1}(1+t)^2/2 .$$
With $\kappa=N/(2\pi)$ and $H=\kappa S$, the cell modes are
$$E_k=\kappa\sum_je^{2\pi ikj/N}h_j$$
and the tested quantity is
$$F_k=\langle[E_{-k},[H,E_k]]\rangle .$$
Why those limits? In the continuum take $E_k=L_k^++L_{-k}^-$ and $H=L_0^++L_0^-$. The Virasoro relations in the vacuum give $F_k=ck^2(k^2-1)/6$ for equal chiral central charges. [The finite argument](../research/folding.md) needs only two modes.

Take expectations in a ground vector $\Omega_N$ of $S$. We assume they are unchanged by $U_r\mapsto U_{r+1}$. For the three-tap test, invariance of products of three bonds suffices.

Half-$E_8$ motivates this. The cell $Y=1\oplus x$ is $u\otimes u$ for the odd fundamental object $u$ of $E_8$, so $N$ cells are $2N$ edges carrying [Temperley–Lieb generators](../research/two-edges.md) with loop value $2\cos\frac\pi{30}$. Take $a=-1$. Shifting a path by one edge exchanges even and odd sectors. Yet the unique ground state on the even half has [invariant expectations](../research/parity.md). Left multiplication by $u$ commutes with every $U_r$ and is invertible, and its unitary polar part composed with the shift moves each $U_r$ one step within the even sector.

## Folding

Put $p=\pi k/N$, $t=e^{-ip}$ and $D(q)=\sum_re^{iqr}U_r$. Splitting $r$ by parity gives
$$E_k=\tfrac{\kappa a}2\big(W(t)D(p)+W(-t)D(p+\pi)\big).$$
The second branch is staggered. Shifting every index by one leaves each expectation fixed and multiplies a cross term by $-1$, so cross terms vanish. With
$$M(q)=\langle[D(-q),[S,D(q)]]\rangle$$
write $J(q)=|W(e^{-iq})|^2M(q)$ for the filtered contribution. The two contributions add,
$$F_k=\tfrac{\kappa^3a^2}4\big(J(p)+J(p+\pi)\big).$$

Write $G=S-\min S$ and $b(q)=\|G^{1/2}D(q)\Omega_N\|^2$. Expanding the bracket at the ground state gives
$$M(q)=b(q)+b(-q).$$
Thus $M$ is even and non-negative. In the double commutator the two outer bond indices can differ by at most two, by locality. Thus $M/(2N)$ is a trigonometric polynomial of degree at most two, and $M(0)=0$ because $D(0)$ commutes with $S$. In $v=\sin^2\frac q2$ this reads
$$\frac{M(q)}{2N}=v\,g(v),\qquad g(v)=A+Bv .$$
At $q+\pi$ the variable is $1-v$.

## Two frequencies, one line

For three taps the two weights are $4(1-v)^2$ and $4v^2$, with $v=\sin^2\frac p2$. Write $v_k$ for this value at $p=\pi k/N$. Put $s=v(1-v)$. The bracket
$$(1-v)g(v)+v\,g(1-v)$$
equals $A+2Bs=g(2s)$, since $g$ is affine. With $K=2Na^2\kappa^3$ this gives
$$F_k=K\,s_k\,g(2s_k).$$

Positivity of $M$ at $q=\pi/N$ and at $\pi$ makes $g$ non-negative at $v_1$ and at $1$, hence on the interval between. For large $N$ the points $x_k=2s_k$ sit near $2v_1$ and $8v_1$. An affine function that is non-negative at $v_1$ can grow from $x_1$ to $x_2$ by at most the factor $(x_2-v_1)/(x_1-v_1)\approx7$. In fact $v_2=4s_1$ and $x_1\le x_2$. The largest growth comes from the line vanishing at $v_1$. With $u=v_1\le1/4$,
$$\frac{x_2-u}{x_1-u}=8(1-u)(1-2u)-\frac1{1-2u}\le7.$$
Thus $g(x_2)\le7g(x_1)$. As $s_2\le4s_1$,
$$0\le F_2\le28F_1 .$$
So $F_1\to0$ forces $F_2\to0$. More generally the second target is $c^++c^-$. The [balance argument](../research/balance.md) gives equality of the charges under the vacuum brackets for this nearest-neighbour density.

The staggered weight is of order $N^{-4}$ but the prefactor is of order $N^4$. That is how bonds oscillating at nearly the finest frequency can affect a test at mode one. The obstruction concerns these modes in the exact ground state. Other densities with the same Hamiltonian and projections to low energies remain possible.

## More taps

Write $W=(1+t)^mV$ with $V(-1)\ne0$. The staggered summand of $F_k$ is then $O(N^{4-2m})$. The affine argument rules out $m\le2$ under the vacuum targets, so [R17](../research/filter.md) needs $m\ge3$. The shortest such filter is $(1+t)^3/4$ on four sites.

Higher commutators see more of the staggered branch. Measure energy from the ground and let $M_j(q)$ be the sum of the two squared norms above with $G^{j/2}$ in place of $G^{1/2}$, divided by $2N$. For order $R\ge1$ the staggered contribution to the sum of squared norms of $(\kappa G)^R E_{\pm1}\Omega_N$ scales as
$$N^{2R+3-2m}M_{2R}(\pi+\pi/N).$$
For this step assume invariance on all bond words. The [moment argument](../research/moments.md) shows that the moment stays bounded below. Thus bounded commutators of order $R$ need $m\ge R+2$. With the two bounds of [R9](../research/two-bounds.md) this gives $m\ge4$. No fixed finite filter meets all orders.

Why the lower bound? The targets force $M_1(\pi)$ to a positive limit. If $\mu=M_3(\pi)$ approached zero, evenness and locality would give $M_3(q)\le\mu+C(q-\pi)^2$. Hölder gives
$$M_0(q)\ge M_1(q)^{3/2}/\sqrt{M_3(q)}.$$
The grid average near $\pi$ would diverge logarithmically as $\mu$ shrank. Parseval bounds that average. Interpolating moments then gives the desired bound at every order.

## Five taps, centred

The centred binomial filter is
$$W(t)=t^{-2}(1+t)^4/8,$$
with weights $(1,4,6,4,1)/8$. For any $W$ with $W(-1)=0$ the current comes from $C_s=i[U_s,U_{s+1}]$ through $Q(t)=tW/(1+t)$. For a double zero or higher, under the Temperley–Lieb relations its time derivative comes from $B_s=2U_s+[U_{s+1},[U_{s-1},U_s]]$ through $R(t)=tW/(1+t)^2$. Here
$$Q(t)=t^{-1}(1+t)^3/8,$$
$$R(t)=t^{-1}(1+t)^2/8 .$$

This is the shortest filter that removes the staggered obstruction at order two. Its five terms sum to the same Hamiltonian after translating by cells. The [five-tap criterion](../research/five-tap.md) transfers the wave equation as a statement about matrix elements and the positive strip estimates from the fine chain, conditional on their validity there.

## What the smooth mode contributes

On the antiferromagnetic Fibonacci chain and the negative half-$E_8$ cup chain a [local inequality](../research/flux-obstruction.md) gives a second obstruction. Even the smooth part of the first energy mode gives a vacuum moment bounded away from zero. The [certificate](../scripts/flux_certificate.py) uses eleven or ten strands, respectively. If the moment remains bounded, a positive part comes from states whose energies above the ground stay above a fixed threshold in microscopic units.

Thus extending the spatial filter cannot give the required raw vacuum bracket. It remains meaningful to test a different density or to restrict intermediate energies in a product. Such a restriction changes what has to be proved about locality.

These binomial filters weight local energy terms. The [four-tap wavelet](wavelets.html) acts on particle positions and builds a refinement. They serve different purposes.

Back to the [overview](overview.html).
