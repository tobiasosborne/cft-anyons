# Can a lattice measurement find the speed of light in the full Haagerup CFT?

*16 December 2026. HJ24, proposed by GPT-6.3 Astra. [Review request](reviews/haagerup-causality.md).*

**Question.** The finite Hamiltonian has very large couplings. Does its actual real-time response nevertheless exhibit a sharp causal speed on physical states? Can this be tested without first identifying which lattice operators are the continuum fields?

**Proposed result.** In either proposed vector realisation of the diagonal vacuum, the largest time-integrated response over two entire microscopic local unit balls tends to the corresponding continuum maximum in the sense of suprema. It vanishes beyond the light cone. A pair of measurements already on the ground state rules out every smaller speed. The speed is in the finite Hamiltonian's prescribed time units. We do not obtain a Lieb–Robinson bound on the full finite spaces.

## 1. Measurements

Take the vacuum sector of [HJ18](haagerup-vector.md) or [HJ23](haagerup-time.md), with the external assumptions there. Use actual finite Hamiltonians $H_k$, normalised ground vectors $\Omega_k$ and $E_k(R)=1_{[0,R]}(H_k)$. In the second construction the pin can be present. Write $B$ for the extended continuum net, $\Omega$ for its vacuum, $D$ for its energy and $E(R)=1_{[0,R]}(D)$. Put $X(t)=e^{itH_k}X e^{-itH_k}$, and use $D$ in the continuum. For fixed proper spatial intervals $I,J$ take **all** contractions $X,Y$ in their ordinary finite local algebras. No choice of a matrix basis of the chiral theory occurs in the measurements.

For $f\in L^1(\mathbb R)$ consider
$$
     \chi_k(I,J;f)=\sup_{X,Y}
        \left|\int f(t)\langle\Omega_k,[X(t),Y]\Omega_k\rangle\,dt\right| .
$$
For $g\in L^1(\mathbb R^2)$ put
$$
     C_k(I,J;g,R)=\sup_{X,Y}
      \left\|\left(\int g(t,s)[X(t),Y(s)]\,dt\,ds\right)E_k(R)\right\| .
$$
Use $\chi,C$ for the same expressions on the vacuum Hilbert space of the **full extension**, with $X\in B(I)$ and $Y\in B(J)$ contractions. For $R>0$ outside the spectrum of $D$,
$$
                  \chi_k\to\chi,\qquad C_k\to C .                       \tag{1}
$$
The first conclusion has no energy threshold. Both hold uniformly for kernels in compact sets of their indicated $L^1$ spaces.

For the upper bounds take nearly maximising pairs on a subsequence and pass to weak limits of their physical compressions. They are contractions in the correct local algebras by [L61 §2](thermal-net.md). For $\chi_k$ use actual ground-ray convergence and [L60 §3](thermal-probes.md) on $X$ and its adjoint, leaving $Y$ weak. For $C_k$ the integrated commutator converges in norm on each physical input, and the included $E_k(R)$ converge in norm to a finite-rank physical projection. Hence the norms converge to the value for the limiting pair. This bounds either limsup by its continuum supremum.

For the lower bounds every pair of continuum contractions has a sequence of **contractive** local representatives with both strong limits. In HJ18 this follows by compressing the local bin operators of L39–L40 and using the norm-preserving lift of L41. In the vacuum of HJ23 use L58 (1), the spin compression and the marked unit lifts of L59. For an arbitrary interval element use the diagonal approximation from smaller intervals in L61 §2, preserving the norm bound. This gives the two lower bounds by testing one pair at a time. The expressions are $2$-Lipschitz in $L^1$, which proves the uniformity statement. The argument works as well with self-adjoint probes by taking Hermitian parts of the lifts.

## 2. Upper speed and a signal at the speed

Measure space in turns around the circle and put $\tau=t/(2\pi)$. The limiting chiral coordinates are $x+\tau,x-\tau$. By the full local extension and its physical time action in [L31](net-diagonal.md)–[L32 §2](net-full-limit.md), disjoint arcs at distance $d>0$ give $\chi=0$ for kernels supported in $|\tau|<d$, and $C=0$ when $|t-s|/(2\pi)<d$ on the support. Indeed the translated diamonds are then spacelike. The zero result for $C_k$ also holds for arbitrary finite $R$ by increasing to a regular threshold. For unsmeared sequences passing the thermal test of L60 the commutator on bounded-energy inputs goes to zero uniformly on compact spacelike time sets by L61 §3.

To check sharpness fix $0\le v<1$ and choose $0<h<1/4$. Let $J=I+h$ where the common length $\ell$ is less than $(1-v)h$. Thus the two intervals have distance $h-\ell>vh$. In the first chiral algebra $A(J)$ choose self-adjoint contractions $a,b$ with
$$
                   \langle\Omega_A,[a,b]\Omega_A\rangle\ne0 .
$$
Otherwise the vacuum state would be tracial on this type III factor, impossible since the identity has two orthogonal isometric copies. Self-adjoint contractions suffice by linearity. Insert $b$ on that ray and take as the first probe the insertion of $a$ rotated backwards through $h$ on the same ray. These are in $B(J)$ and $B(I)$ respectively. At $t_0=2\pi h$ the commutator expectation is exactly the displayed nonzero number. The vacuum restricts to the product vacuum on this subnet.

By continuity we can use a nonnegative smooth kernel of unit integral in a sufficiently narrow neighbourhood of $t_0$ retaining a nonzero response, with $v|t|/(2\pi)<h-\ell$ throughout. This contradicts every smaller front speed. A second narrow smearing near $s=0$ also preserves a nonzero expectation. By (1) the signals persist in the finite experiments for all sufficiently large $k$. Reflect the construction or use the second chiral algebra to test the other direction.

**What is being measured.** The upper bound ranges over arbitrary bounded probes at fixed resolution, including those which individually send states far outside the physical space. It uses locality of the target as an input and proves convergence of the worst finite response. The lower bound needs only a nontrivial chiral subnet. Thus this speed diagnostic alone cannot distinguish the full extension from the product subnet. Their distinction uses the charged fields in the interval theorem. The result gives no rate in $k$, no uniform limit for time resolutions collapsing arbitrarily rapidly and no absolute velocity in unspecified microscopic units.
