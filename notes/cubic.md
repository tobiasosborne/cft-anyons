# Why the central term is cubic

*Reading note, 14 December 2026*

What limits the central term of a Virasoro bracket to a cubic? For the lattice modes considered here the answer is a count. Only order $N$ pairs of local densities can fail to commute. Their commutators cost order $N^2$, and each difference in the Fourier index saves a factor $1/N$. The fourth difference disappears. The third can survive.

## Assumptions

Work with one chirality on a ring of $N$ sites and put $\omega=e^{2\pi i/N}$. The modes are
$$L_{m,N}=\sum_j\omega^{mj}\ell_j+\delta_{m,0}a_N ,$$
with $a_N$ real and the same self-adjoint density $\ell_j$ for every $m$. Each $\ell_j$ has norm at most $CN$ and commutes with every observable supported more than $R$ sites from $j$. Two densities commute when their sites are more than $R$ apart.

To identify that surviving term, assume the following three properties.

- **Common lifts.** A dense subspace $\mathcal{D}$ of a Hilbert space $\mathcal{H}$, isometries $J_N$ into $\mathcal{H}$ and linear maps $\Lambda_N$ from $\mathcal{D}$ to the lattice with $J_N\Lambda_N\xi\to\xi$. For each $m$ an operator $L_m$ maps $\mathcal{D}$ into itself, and $J_NL_{m,N}\Lambda_N\xi\to L_m\xi$. One lift serves every mode.
- **Ward identities against all modes.** On $\mathcal{D}$, for $i\in\{0,\pm1\}$ and every $n$,
$$[L_i,L_n]=(i-n)L_{i+n}.$$
Relations among $L_0,L_{\pm1}$ alone would not suffice.
- **Irreducible coarse observables.** A family of operators on $\mathcal{H}$ with trivial commutant, each the strong-$*$ limit of $J_NA_NJ_N^*$ with $A_N$ uniformly bounded and supported over a proper closed arc of the circle.

These are hypotheses on any proposed model. The [full proof](../research/virasoro.md) treats both chiralities, assuming also that each global Möbius action commutes with the opposite modes. Since $J_N$ is isometric and one mode can be moved across the inner product, matrix elements of brackets between lifts converge to those of the limiting brackets.

## Fourth differences

Fix the total mode $k$. Each pair $j,l$ contributes the relative phase $\phi=\omega^{j-l}$, so
$$[L_{m,N},L_{k-m,N}]=\sum_{j,l}\phi^{m}\omega^{kl}[\ell_j,\ell_l] .$$
A forward difference $\Delta$ in $m$ multiplies each term by $\phi-1$. Only the pairs with $1\le|j-l|\le R$ survive, at most $2RN$ of them, each with $|\phi-1|\le2\pi R/N$ and commutator norm at most $2C^2N^2$. The $p$-th difference therefore has norm at most
$$4RC^2N^3\Big(\frac{2\pi R}{N}\Big)^p .$$
For $p=4$ this is $O(1/N)$. The fourth difference vanishes in the limit, and
$$D_k(m)=[L_m,L_{k-m}]-(2m-k)L_k$$
is, between any two vectors of $\mathcal{D}$, a polynomial of degree at most three in $m$.

## Four roots

The Ward identity with $i=m$ gives $D_k(m)=0$ for $m\in\{0,\pm1\}$. With $i=k-m$ and antisymmetry it gives $D_k(m)=0$ for $m\in\{k,k\pm1\}$. Away from total mode zero these sets jointly contain at least four integers, and a cubic with four roots vanishes. At $k=0$ the roots $0,\pm1$ leave
$$D_0(m)=(m^3-m)B$$
for a single form $B$. Here the Ward identities against all modes were essential.

## A local average

For $p=3$ the bound above is $K=4RC^2(2\pi R)^3$, uniform in $N$. For a continuous weight $g$ on the circle, still writing $\phi=\omega^{j-l}$, put
$$C_N(g)=\sum_{j,l}g(l/N)(\phi-1)^3[\ell_j,\ell_l],$$
of norm at most $K\|g\|_\infty$. With $g(x)=e^{2\pi ikx}$ it is the third difference at $m=0$ of $[L_{m,N},L_{k-m,N}]$. As $\Delta^3(m^3-m)=6$, its limit is $6B\delta_{k,0}$. The bound at $k=0$ makes $B$ a bounded form. Uniform approximation by trigonometric polynomials gives the weak operator limit on the unit circle for every continuous $g$,
$$J_NC_N(g)J_N^*\to6B\int_0^1 g(x)\,dx.$$

Now take a coarse observable $A$ supported over an arc $I$, and choose $g\ge0$ with $\int g=1$ supported at positive distance from $I$. Every term of $C_N(g)$ is a commutator of densities placed away from $I$, so $C_N(g)$ commutes with $A_N$ for large $N$. Strong-$*$ convergence and the uniform bound carry this to $BA=AB$. Irreducibility makes $B$ a multiple $b$ of the identity, and $b$ is real because $[L_2,L_{-2}]-4L_0$ is Hermitian. With $c=12b$,
$$[L_m,L_n]=(m-n)L_{m+n}+Z_{m,n},$$
$$Z_{m,n}=\frac{c}{12}(m^3-m)\delta_{m+n,0}.$$

If $\Omega\in\mathcal{D}$ is a unit vector with $L_0\Omega=L_2\Omega=0$, then
$$\|L_{-2}\Omega\|^2=\langle\Omega,[L_2,L_{-2}]\Omega\rangle=\frac c2 ,$$
so $c\ge0$.

## Moments of the current

Write $h_j=2\pi\ell_j/N$ for the unscaled density and, in normalised lifts of any unit vector of $\mathcal{D}$,
$$b_r=\frac1N\sum_l\langle[h_{l+r},h_l]\rangle .$$
Since $\langle C_N(1)\rangle\to c/2$, expanding $(\omega^{\pm r}-1)^3$ to leading order gives
$$c=-8\pi i\lim_{N\to\infty}\sum_{r=1}^R r^3b_r .$$
In the vacuum $\langle[L_1,L_{-1}]\rangle=2\langle L_0\rangle=0$, while the lattice bracket is $(iN^2/\pi)\sum_r rb_r$ up to bounded terms, so $\sum_r rb_r\to0$. Thus the third moment determines the central charge and the first moment vanishes in the limit. At range one $r^3=r$ and $c=0$, which is the identity $\sin2\theta=2\cos\theta\sin\theta$ of the [range study](../research/range.md). Range two is the first that can carry a central charge, with $b_1+2b_2\to0$ and $c=-48\pi i\lim b_2$.

So the natural density adds to a nearest-neighbour seed $e_j$ its current,
$$h^\pm_j=\alpha e_j\pm\beta q_j,\qquad q_j=i[e_j,e_{j+1}] ,$$
which lives on three sites. The current is the commutator that moves energy across a bond, and transport of the energy sum fixes $\beta=-2\alpha^2$ under the hypotheses of the same study.

## A half-E₈ benchmark

Now assume the vacuum limits for both chiralities at modes 1 and 2, including vanishing mixed commutator expectations. Take [half-$E_8$](../research/half-e8.md) with one copy of each charge per site, $X=1\oplus x\oplus y\oplus t$. The [closed chain](../research/virasoro.md) sums, over cyclic labellings $a$, the tensor products of the spaces $\text{Hom}(a_{j+1},a_j\otimes X)$. Fix a unit vector $v$ in $\text{Hom}(1,X\otimes X)$ and let $e_j$ be the projection $vv^*$ on sites $j,j+1$. Define the four-site observable
$$\tau_j=[e_{j+2},[e_j,e_{j+1}]]$$
and its average $T_N=\frac1N\sum_j\langle\tau_j\rangle$. Among second-neighbour commutators of $h^\pm$ only $[e_{j+2},q_j]=i\tau_j$ is odd in the chirality, so $b^+_2-b^-_2=2i\alpha\beta T_N$. The two central charges agree because $h^+_j+h^-_j=2\alpha e_j$ has range one. Hence, by the [balance study](../research/balance.md),
$$T_N\to\frac{c}{48\pi\alpha\beta}\quad(\alpha\beta\ne0).$$
At $\beta=-2\alpha^2$ and the comparator $c=8$ this reads
$$T_N\to-\frac{1}{12\pi\alpha^3} .$$
As $\|\tau_j\|\le\frac12$, passing requires $|\alpha|^3\ge1/(6\pi)$.

The test reads only four-site marginals of a proposed family of states. If $T_N$ has another limit, or none, then that seed, those coefficients and those states cannot carry vacuum limits with $c=8$. Passing leaves the lifts, Ward identities, irreducibility and criticality to be proved. The value $c=8$ is itself a conditional comparator from the [quantum double](../research/half-e8-channel.md), and $\beta=-2\alpha^2$ rests on the transport hypotheses of the [range study](../research/range.md). No half-$E_8$ family of states has been tested.

A [second argument](../research/transport.md) starts from energy transport and positivity. It replaces the all-mode Möbius assumptions above by a first-mode normalisation and requires locality of the limiting averages across scales.

For the smaller [two-label site](../research/generator.md), the uniform Temperley–Lieb chain offers a further test. The [two-mode inequality](folding.html) rules out its symmetric three-tap density at nonzero central charge, even though its total current is conserved.

Back to the [overview](overview.html).
