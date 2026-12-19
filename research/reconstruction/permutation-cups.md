# Which permutation actions give a finite categorical prescription?

*19 December 2026. PR57, by GPT-6.3 Astra. Proposed.*

The first application of [PR56](permutation-layers.md) uses just the permuted Fibonacci strands. It has a multiplicity-free generating site, including examples in which **every** generating site containing the unit has dimension strictly greater than four. The second application adds actual critical spins to implement an equivariantisation of a compatible layer without changing the underlying category before equivariantisation.

## 1. A multiplicity-free nonintegral family

**Inputs.** Take any finite group $K$ acting faithfully by permutations on $r\ge1$ coordinates. Use the unitary Fibonacci category with the cup $\beta$ of [F1 §1](../fibonacci-tree.md#1-two-hamiltonians-on-the-same-degrees-of-freedom), $\tau^2=1+\tau$, $\varphi=d_\tau=(1+\sqrt5)/2$. Form the unitary equivariantisation
$$
                 \mathcal E=(\mathrm{Fib}^{\boxtimes r})^K
$$
of [PR56 §2](permutation-layers.md#2-a-finite-equivariant-site), with no other layer. Use the single Fibonacci estimates in [PR14 F-A](families.md#1-a-family-on-both-sides-of-loop-value-two) and [R63.1](../uniform-conformal.md#1-energy-measurements) including their recorded inputs. These use [A49.2](../crossing-source.md#2-matching-the-crossing-conventions) with Evans Lemma 8.1(2), [R47.1](../transfer-bulk.md) on the six-vertex pressure, [R61.1](../virasoro-growth.md) on Virasoro characters and the A60.2 rates with the [reviewed diagram transfer](../reviews/diagram-rate.md). See the [scope correction](../reviews/uniform-conformal.md). No further crossing, gap, or scaling-limit assumption on the new models is made.

Use the permuted strand $\widetilde u=\tau^{\boxtimes r}$, the site $\widetilde Y=\widetilde u^2$ and the heat bonds
$$
         \widetilde A=\sum_{i=1}^r (U_i-\varphi^{-1}1),\qquad
         \widetilde B=\sum_{i=1}^r U_i,\qquad
         U_i=\varphi\beta\beta^*\ \text{in coordinate }i.             \tag{1}
$$
Pad by identities in all other coordinates. Use $h_j=-\widetilde B_j-(\widetilde A_j+\widetilde A_{j+1})/2$ in the geometry of [PR10](pressure.md#1-bonds-measurements-and-the-spatial-transfer).

**Output PR57.1.** This fixed word of range at most two on a multiplicity-free generating site containing the unit satisfies [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input) on all large even sizes with
$$
                   v=\frac{\pi^2\sin(\pi/5)}{\pi/5}.
$$
Each ray has charge $7r/10$ on every resulting common extraction. The category is nonintegral. If the permutation action is transitive and $r\ge3$, every generating site $Z$ containing the unit in this category satisfies
$$
                       d_Z\ge1+\varphi^3>4 .                          \tag{2}
$$
In particular no choice $Z=a\bar a$ with $d_a\le2$ generates it. This last assertion concerns sites in the specified category, without a claim about a different Morita representative.

**⟨1⟩1.** The one-layer hypotheses of [PR56.5](permutation-layers.md#5-preparation-and-physical-time) hold.

> **⟨2⟩1.** The finite sign and all four comparisons of PR56 (1) hold.
>
> **Proof.** The standard symmetric cup is $\sqrt\varphi\,\beta$ by the overlap $1/\varphi$ of F1. The square of the strand contains both simples. Use PR14 F-A steps 1–2 for one layer at rate one. They give the sign and both strict PR10 tests on large even lengths. Apply PR56.1, since $\mathcal D_{\rm Fib}=1+\varphi^2>1$.
>
> **⟨2⟩2.** The shrinking and vacuum comparisons hold in the required coordinates.
>
> **Proof.** PR14 F-A step 3 gives the unit test of [PR11 W3](windows.md#3-the-vanishing-window-test). The unshifted fine sum differs from the heat of (1) per layer by the scalar $n/\varphi$. It cancels in $D_n$ and in each fixed nonzero harmonic at large sizes. In the notation of R63.1 the scaled generator is $D_n/v$ and its energy mode is $E_{m,n}/v$, with the same whole-cell length and boundary-centred density as here. The first limit of R63 (2) at time $tv$ gives PR1 (III) after applying the additional contraction $e^{-aD_n}$ and multiplying by $v$. The second limit at $|m|=1$ gives the vanishing first harmonics.
>
> **⟨2⟩QED.** The strand dimension is greater than one. Combine both substeps.

**⟨1⟩2.** The site and interaction pass all four tests, with the stated charges.

**Proof.** Apply PR56.2 and PR56.5 to step 1. Multiplicity-freeness follows since $1+\tau$ is multiplicity-free. At $|m|=2$ the excited terms on the product vacuum are orthogonal by translation invariance in each factor and zero expectation at this nonzero harmonic. Their sum is invariant. Thus the squared damped norm for $E_{\pm2,n}/v$ is $r$ times the single-layer value. By R63.1 at time $av$ and its norm limit, the single-layer value tends to $e^{-4av}(7/10)/2$. Use [PR1 (7)](principle.md#3-one-positive-time-comparison).

**⟨1⟩3.** $\widetilde u$ is a simple object of irrational dimension.

**Proof.** Its underlying object is simple and the scalar endomorphisms are invariant. Its dimension is $\varphi^r$ by PR56.2 step 1. Each positive power has a strictly positive coefficient of $\varphi$ in the integer basis $1,\varphi$ by $\varphi^2=1+\varphi$.

**⟨1⟩4.** For transitive $K$ and $r\ge3$ the bound (2) holds.

> **⟨2⟩1.** The underlying object of $Z$ has some nonempty support $S$ of $\tau$ entries among its simple tuples, and contains that entire orbit with multiplicities at least one.
>
> **Proof.** With only empty support, every power has only empty support and cannot contain $\widetilde u$. Equivariance identifies multiplicities along each orbit.
>
> **⟨2⟩QED.** For $|S|=1$ the orbit contributes $r\varphi>\varphi^3$. For $|S|=2$ a single fixed pair would contradict transitivity, so the contribution is at least $2\varphi^2>\varphi^3$. Larger supports cost at least $\varphi^3$ each. Add the separate unit dimension.

**⟨1⟩QED.** Steps 1–4 give the claims by multiplicativity of dimension. The finite prescription can use the permutation presentation or any unitary tensor identification with it, transporting the cup and bonds. No target theory or choice of continuum energies enters (1).

## 2. Selecting from a finite presentation

**Inputs.** Suppose a unitary fusion category is given by exact simple objects, fusion multiplicities, unit and associator matrices in orthonormal splitting bases, and belongs up to unitary tensor equivalence to the family of §1. No preferred permutation presentation is assumed.

**Output PR57.2.** There is a choice of (1) from these data by finitely many compact matrix problems. This statement concerns exact finite data. It makes no complexity assertion or decision claim about approximate input matrices.

**⟨1⟩1.** There are finitely many candidate permutation presentations.

**Proof.** By PR56.2 the global dimension is $|K|(1+\varphi^2)^r$, bounding $r$. Faithfulness identifies $K$ with a subgroup of the finite symmetric group on that many letters. Use all subgroups at the indicated finite list of degrees.

**⟨1⟩2.** Each candidate has a finite unitary presentation together with (1).

**Proof.** Use the product of the Fibonacci splitting bases and the permutation action on them. Take the direct sum of the inductions of the finitely many simple tuples. By PR56.2 step 1 its equivariant endomorphism algebra is the finite matrix subalgebra cut out by the group equations and contains representatives of every simple as ranges of minimal projections. Keep one per matrix block. Compute the splitting spaces in tensor products by the same invariant arrow equations and choose orthonormal bases. The associator, site and bond matrices are the restrictions in these bases. All choices of projections and bases can be made in finite dimension.

**⟨1⟩3.** A unitary tensor identification, when one exists, can be chosen by compact matrix constraints.

**Proof.** Enumerate simple bijections preserving the unit and multiplicities. An identification of splitting spaces on each triple is a unitary matrix, including the unit constraints. Require it to take the two associator expansions into one another on every quadruple, by applying the chosen matrices on both trivalent vertices in each bracketing. These finite equations are necessary by naturality and coherence. Conversely the bijection extends by direct sums on the simple matrix categories, and the splitting matrices specify its tensorator on simple pairs by their isotypic decompositions. Extending by identities on multiplicity coordinates gives naturality on sums, and the quadruple and unit equations give coherence there by additivity. Thus the solution sets are closed in finite products of unitary groups. In fixed orders take the first nonempty such system and successive minima of its real coordinates, including the imaginary parts as separate real coordinates.

**⟨1⟩QED.** The promise and steps 1–3 give a finite choice. Transport (1) by the identification. The unitary tensor equivalence takes simple punctures and their crossings to those in the other presentation by conjugating the crossing with the tensorators, with the inverse equivalence undoing this operation. It preserves the standard traces and dual solutions up to unitary identification as in PR56.2 step 1. Thus the bends of [A1](../annulus-lattice.md#2-results), the whole word algebras and the common spectra and measurements in PR1 agree after transport. Use §1.

## 3. A permuted spin layer on the trivial category

**Inputs.** In $\mathrm{Vec}$ take $u=\mathbb C^2$ with cup $\sum_{x=\pm1}|x,x\rangle$. Write $X$ for spin flip, $Z$ for the diagonal sign and choose
$$
     A=Z\otimes Z,\qquad
     B=Z\otimes Z+X\otimes1+1\otimes X .                             \tag{3}
$$
There are $n$ whole cells and $L=2n$ spins. Number the spins so that $B_j$ acts on $2j,2j+1$, starting at $j=0$. Put $C_i=Z_i Z_{i+1}$. The density is
$$
        h_j=-C_{2j}-(C_{2j-1}+C_{2j+1})/2-X_{2j}-X_{2j+1}.          \tag{4}
$$
Use the periodic spin calculation of [PR52.1](group-transport.md#1-the-energy-measurements) on a single bit at each of $L$ positions, and the finite occupied-mode basis of [F7.1](../ising-punctures.md#1-the-dictionary-on-the-four-components) with periodic spin seam and both parities. Use [PR43.3](annular-preparation.md#3-a-check-on-critical-spin-rings) with its A49.2 crossing input at $\sqrt2$. Take all large even $n$.

**Output PR57.3.** This spin layer satisfies the finite sign (R), all of [PR56 (1)](permutation-layers.md#1-two-consequences-of-the-strict-tests) including the spatial ratio with $\mathcal D=1$, the shrinking test at every fixed positive aspect, and PR1 (III) at $v=2\pi$ for any positive heat times. On the vacuum, at either second harmonic,
$$
            \lim_n\|e^{-aD_n}E_{\pm2,n}\Omega_n/v\|^2
                            =\tfrac14 e^{-4av},\qquad a>0.            \tag{5}
$$
Here $D_n,E_{m,n}$ use the actual density (4). The factor of two in blocking is part of the time scale.

**⟨1⟩1.** The finite sign and shrinking test hold.

**Proof.** By the turn formula of [A24 §1](../turned-strip.md#1-the-cut), $S_u(A)$ is the outer product of $\sum_x x|x,x\rangle$ with itself, killing the cup. $B=B^\vee$ is Hermitian, so its turn is Hermitian by PR20.1 step 4. The sum in (4) is the periodic spin Hamiltonian $-\sum_i(C_i+X_i)$. A word effect on $k$ cells is a matrix on $2k$ consecutive spins. Apply PR43.3 at time $bn=bL/2$.

**⟨1⟩2.** For the full spin space the top of the heat sum and its bulk-subtracted expansion are
$$
             \Lambda_n=2\csc(\pi/(4n))
                        =8n/\pi+\pi/(12n)+O(n^{-3}).
$$
The fourth line of PR56 (1) follows. For $b>0$, $Z_n(b)=H_n(b)$ tends to
$$
    Z(b)=\frac12\left[
       \prod_{j\ge0}(1+e^{-s(j+1/2)})^2+
       \prod_{j\ge0}(1-e^{-s(j+1/2)})^2\right]
             + e^{-s/8}\prod_{j\ge1}(1+e^{-sj})^2,\qquad s=2\pi b .  \tag{6}
$$

> **⟨2⟩1.** The periodic spin sectors have the even Neveu–Schwarz branch and the odd Ramond branch, with $D_n=2\pi K_{2L}$ in F7.1.
>
> **Proof.** Use [F6.1 step 2](../ising-selection.md#1-four-rings-from-one-interaction) at periodic seam and the convention $\varepsilon=-s_{\rm parity}\chi$ of F7.1 with $\chi=1$. The spin top is $2\csc(\pi/(2L))$ by F6.1 and PR52 §1. The factor in $K_{2L}$ is $L/(4\pi)$, giving the stated equality and expansion. Thus $n(q\Lambda_n-\Lambda_{qn})\to\pi(q-q^{-1})/12$.
>
> **⟨2⟩QED.** The two positive half-integer branches in F7.1 restricted to even occupation give the half-sum of products. For integers the zero-mode choice is fixed by odd parity, giving exactly one term for each pair of occupation sets. Its offset tends to $1/8$. The single midpoint on the finite integer grid goes to infinite energy. The bound $K_{2L}\ge 2E_*/\pi$ of F7.3 step 1 with $E_*$ the sum of offsets dominates the increasing lists by summable products at every fixed $b$. This proves (6).

**⟨1⟩3.** The first three lines of PR56 (1) hold.

> **⟨2⟩1.** As $s\downarrow0$, with $I=\int_0^\infty\log(1+e^{-x})\,dx>0$,
> $$
>                        Z(b)=e^{2I/s}(1+O(s)).
> $$
>
> **Proof.** Put $f(x)=\log(1+e^{-x})$. Its second derivative is integrable. Midpoint and trapezoid sums on intervals of length $s$ give
> $$
>    \sum_{j\ge0}f(s(j+1/2))=I/s+O(s),\qquad
>    \sum_{j\ge1}f(sj)=I/s-f(0)/2+O(s).
> $$
> Indeed on each interval either integration error is bounded by $2s^2$ times the integral of $|f''|$ there, by subtracting an affine Taylor polynomial with integral remainder. In (6) the first positive product has prefactor $1/2$, the last acquires $e^{-f(0)}=1/2$, and the product with minus signs is bounded by one.
>
> **⟨2⟩QED.** The high-temperature divergence follows. The spatial ratio tends at fixed $b$ to $e^{-\pi b/8}Z(b/2)/Z(b)^2$ by step 2, hence to one as $b\downarrow0$. At the other extreme $Z(b)\to1$ as $b\to\infty$ directly by (6).

**⟨1⟩4.** For fixed nonzero integer $m$ and any $a>0$, the damped vacuum output of the blocked mode differs in norm by $o(1)$ from that of half the unblocked mode with the same damping operator $e^{-aD_n}$.

> **⟨2⟩1.** Put $\kappa=2\pi m/L$. After factoring $-n e^{i\kappa i}$ at spin $i$ in the blocked sum, the coefficients of $(C_i,X_i)$ are $(1,1)$ at even $i$ and $(\cos\kappa,e^{-i\kappa})$ at odd $i$.
>
> **Proof.** Read (4). At an odd edge ending between two blocks take the mean of their phase weights. On an odd spin use the weight of the preceding even spin.
>
> **⟨2⟩2.** The parts with a further factor $(-1)^i$ after splitting each pair of coefficients into its mean and alternating part vanish on the vacuum after damping.
>
> **Proof.** Under one spin translation these outputs have momentum $m+L/2$ modulo $L$ up to sign, since the ground has shift one. Every occupation with this shift has $E_*\ge|P_*|\ge L/2-|m|$ by F7.1, so $D_n$ is bounded below there by $4(L/2-|m|)$. Even the full operator bound $O(n^2)$ is suppressed by the fixed positive damping.
>
> **⟨2⟩3.** For the mean coefficients, the only difference from half of the mode of [PR52 (1)](group-transport.md#1-the-energy-measurements) on $L$ sites is a term of norm $o(1)$ on the vacuum before damping.
>
> **Proof.** The mean flip coefficient is $(1+e^{-i\kappa})/2$ in both sums, and the mean edge coefficient differs by $(\cos\kappa-1)/2=O_m(L^{-2})$. On the periodic vacuum,
> $$
>              \left\|\sum_i e^{i\kappa i} C_i\Omega_n\right\|
>                                                =O_m(\sqrt L).
> $$
> Indeed in the Majorana notation of PR52.1 steps 1–3, the edge terms alone select the odd bonds. Splitting the odd indicator into its constant and alternating parts gives a linear combination of $W_m,W_{m+L}$ with coefficients of modulus $1/2$ on the $2L$ Majoranas. Neither index vanishes modulo $2L$ eventually. For each index only two creators contribute with fixed sum modulo $2L$, giving $O(L)$ orthogonal unordered pairs of bounded amplitudes as in PR52.1 step 3. The edge discrepancy therefore costs $O_m(n L^{-3/2})$.
>
> **⟨2⟩QED.** Combine all three substeps with contraction of the heat.

**⟨1⟩QED.** The unblocked scaled generator is $2D_n$. Apply PR52.1 with the two heat times divided by two and speed $4\pi$. Step 4, also at the sum of the two times, gives (III) at $2\pi$. At $|m|=2$ PR52 (2) gives squared weight $1/4$ after dividing the unblocked mode by $4\pi$. Its vacuum output is concentrated at unblocked energy $8\pi$ by PR52.1 steps 3–4. This yields (5). Use steps 1–3 for the remaining assertions.

## 4. A compatible action on another input

**Inputs.** Let $\mathcal B_0$ be a nontrivial unitary fusion category with the finite reflection assumptions and both strict ratios of [PR10](pressure.md), [PR11 (S)](windows.md#3-the-vanishing-window-test) at some $b>0$, and PR1 (III) at $a,t,v>0$ on all sufficiently large even rings. Supply the compatible unitary action specified in [PR56 §2](permutation-layers.md#2-a-finite-equivariant-site). In particular $u_0$ is equivariant, its chosen cup is equivariant and both bonds are invariant. Let $K$ act faithfully on $r$ letters, for example by its regular permutation action. This permutation action is separate from the action on $\mathcal B_0$.

**Output PR57.4.** On $\mathcal B_0^K$ all four tests of PR1 hold on large even rings for the following fixed choice. Use the equivariant strand with underlying object
$$
                 u_0\otimes(\mathbb C^2)^{\otimes r},
$$
where the vector space denotes multiplicity, acted on by permutation of the $r$ factors. Use its square as site and add to the original two bonds the $r$ copies of (3) multiplied by $v/(2\pi)$. The time scale remains $v$. On each simultaneous extraction the two ray charges of the original layer each increase by $r/2$.

**⟨1⟩1.** All estimates of PR56.5 hold on the individual layers.

**Proof.** Apply PR56.1 to $\mathcal B_0$, and §3 to the spin layer. Multiplying both spin bonds by a positive constant multiplies the heat generator, subtracted energies and energy modes by that constant. It replaces each aspect by its positive multiple in PR56 (1) and the shrinking test. The vacuum comparisons are available at all positive times by §3, so the chosen multiple gives (III) at $a,t,v$ and the same squared weights in units of $v$.

**⟨1⟩2.** The product construction lives in $\mathcal B_0^K$.

**Proof.** A factor of $\mathrm{Vec}$ in the exterior product only supplies multiplicities. More explicitly, on the full product with $r$ factors of $\mathrm{Vec}$, send a tuple $(x,V_1,\ldots,V_r)$ to $x$ with multiplicity $\bigotimes_i V_i$. The Hom formula is the tensor product of the original Hom space and all matrix spaces on the multiplicities. Tensor products use the ordinary reorderings of vector spaces, coherent because each composite gives the same permutation on pure tensors. This is a unitary tensor equivalence, essentially surjective by using one-dimensional factors. It intertwines the action using precisely the permutation maps in the output, including on tensor products. Equivariance transfers in both directions. The strand, cup and bonds of PR56 consequently have the indicated interpretation, with generation proved in PR56.2.

**⟨1⟩QED.** Use PR56.5 with steps 1–2. The second-harmonic vectors of the individual layers in the total vacuum output are mutually orthogonal also after damping, as in §1 step 2. Restriction leaves the summed vector unchanged by PR56.5 step 4. Equation (5) with the rescaling adds $r/2$ on each ray by PR1 (7).

**Scope.** The multiplicities in §4 carry propagating degrees of freedom. This argument supplies no multiplicity-free assertion there. It assumes compatibility with the chosen strand and bonds, and does not cover an arbitrary tensor action on a category known only to satisfy PR0. For a faithful permutation of identical Fibonacci layers, §1 uses the intrinsic site with no extra spins. No assertion identifies a limiting net with a specified continuum orbifold.
