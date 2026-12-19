# Do the four direct tests hold for both untwisted group categories?

*19 December 2026. PR52, by GPT-6.3 Astra. [Review](../reviews/reconstruction/group-transport.md).*

Take any nontrivial finite group $G$. Choose a faithful signed permutation action on $m$ bits, for example the permutation of coordinates indexed by $G$ by left multiplication. This gives a prescription for $\operatorname{Rep}G$ and $\mathrm{Vec}_G$ with trivial associator. In the graded case there need not be a free action on the cube. Embedding the spin at **one** site into a sum of regular representations and using a fixed penalty resolves that problem.

[A39](../selection.md) studies selection and [F25](../faithful-double.md) the sectors on a refinement tower. Here we verify [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input) directly, on **all large even sizes**. We use the finite spin identities, the full-matrix arc estimate of [PR43](annular-preparation.md), and a Fourier calculation on the actual local density. We do not infer (I) from convergence of previously chosen operators.

## 1. The energy measurements

**Inputs.** Let $V=\ell^2(\{\pm1\}^m)$ with the indicated permutation action on its basis. On the spin ring take
$$
 h_j=-\sum_{c=1}^m\left(Z_{j,c}Z_{j+1,c}
                         +\tfrac12(X_{j,c}+X_{j+1,c})\right),          \tag{1}
$$
where $X$ flips a sign and $Z$ reads it. Use all seams $d\in G$, $x_{j+n}=d x_j$, and $D_{d,n}=n(\sum h_j+\Lambda_n)$ with $\Lambda_n=2m\csc(\pi/(2n))$ as in PR43 §4. Use the parity and Fourier bases of [F6.1](../ising-selection.md), [F7.1](../ising-punctures.md), and signed cycles as in [F11.1 step 4, F11.2 (4)](../cube-rings.md). For harmonic $u\in\mathbb Z$ write $E_{u,n}$ for the PR1 modes with (1) and $e_n=-\Lambda_n$.

**Output PR52.1.** On the direct sum of spin rings, PR1 (II) holds. The periodic vacuum satisfies PR1 (III) at $v=4\pi$, for all positive heat times, and at each fixed $u\ne0$
$$
    \lim_n \|E_{u,n}\Omega_n/(4\pi)\|^2
                      =\frac{m}{24}(|u|^3-|u|).                      \tag{2}
$$

**⟨1⟩1.** Unfold a signed cycle of length $l$ into a run of $ln$ spins. Put $M=2ln$, $\kappa=2\pi u/n$, $s=lu$. In each run parity the contribution to $E_{u,n}$ for $u\ne0$ is
$$
 n e^{-i\kappa/2}\left(\frac{1+\cos(\kappa/2)}2 W_s+
                   \frac{\cos(\kappa/2)-1}2 W_{s+M/2}\right),\qquad
 W_b=-i\sum_{j=0}^{M-1}e^{2\pi i bj/M}\gamma_j\gamma_{j+1},           \tag{3}
$$
where $\gamma_M=\varepsilon\gamma_0$ with the F7.1 twist.

**Proof.** Across the $l$ runs of $n$ sites the weights repeat with period $n$. Following a coordinate across each join absorbs its sign by a constant flip of the next run, leaving only the total sign. Apply the Hadamard and F6.1 step 2. At Majorana bond $2j+1$ the weight is $e^{i\kappa j}$, at $2j$ it is $e^{i\kappa(j-1/2)}\cos(\kappa/2)$ from the two half-site terms. Splitting these by parity gives (3).

**⟨1⟩2.** On the direct sum, with $P_n(K)=1_{[0,K]}(D)$, $\|P_n(K)E_{u,n}P_n(K)\|\le C_m(1+K+|u|)^2$.

> **⟨2⟩1.** Only $0<|u|<n/4$ needs the Fourier estimate. In this range the second term of (3) has full norm at most $C_m u^2$.
>
> **Proof.** At zero use $E_{0,n}=D$. At $|u|\ge n/4$ bound the full sum by $2mn^2$. For the second term use $\|W_b\|\le M$ and $1-\cos(\kappa/2)\le\kappa^2/8$.
>
> **⟨2⟩2.** Put $\Gamma_p=M^{-1/2}\sum_j e^{2\pi ipj/M}\gamma_j$ on the Fourier grid $e^{2\pi ip}=\varepsilon$ modulo $M$. Then
> $$
> W_s=-i\sum_{p+q=s\bmod M} e^{-2\pi iq/M}\Gamma_p\Gamma_q.
> $$
> On the band in step 2 only terms with both grid points within $C_m K$ of $0$ or $M/2$ modulo $M$ can contribute.
>
> **Proof.** Invert the Fourier transform, using $\gamma_M=\varepsilon\gamma_0$. Since $s\ne0\bmod M$, no pair is opposite and the two factors anticommute. Apart from the two possible zero modes, each factor creates or removes a frequency of energy $4n|\sin(2\pi p/M)|$ in the scaled sum by F7.1. With no opposite pair a frequency acted on must be occupied on at least one of the two band vectors in the occupation basis, or the term vanishes. All excitation costs and the run offsets in PR43.4 step 1 are nonnegative for large sizes. The sine bound gives the claim, including the zero modes.
>
> **⟨2⟩3.** The compressed first term has norm $O_m((1+K)^2)$.
>
> **Proof.** For $K$ larger than a small fixed multiple of $n$ the full bound suffices. Otherwise choose this multiple so $C_m K<M/16$. Since $|s|<M/8$, the two surviving points must be near the same zero. There are $O_m(1+K)$ such pairs. Combining the two orders gives coefficient difference $|e^{-2\pi iq/M}-e^{-2\pi ip/M}|\le C'_m K/M$. The Majorana Fourier factors have norm at most $\sqrt2$ by anticommutation. Multiply by $n$.
>
> **⟨2⟩QED.** Sum the run bounds and take maxima over parities and seams.

**⟨1⟩3.** On the periodic vacuum at fixed $u\ne0$, the second term of (3) tends to zero in norm.

**Proof.** Each cycle has $l=1$ and the vacuum is Neveu–Schwarz. In the Fourier expansion for $W_{s+M/2}$ at large $n$ the sum of indices is nonzero modulo $M$. Only two creators can contribute. After combining the two orders there are $O(M)$ orthogonal pair vectors with uniformly bounded coefficients and norms. Hence $\|W_{s+M/2}\Omega_n\|=O(\sqrt n)$. The prefactor in (3) is $O_u(1/n)$.

**⟨1⟩4.** For $u>0$ the surviving pairs of $W_s$ have $0<p<q$, positive half-integers with $p+q=u$. For $u<0$ use their images $p\mapsto M/2-p$ at sum $|u|$ before reflection. Each pair energy tends to $4\pi |u|$.

**Proof.** The creators have indices strictly between $0$ and $M/2$ by F7.1. Use the congruence of step 2, anticommutation and the individual sine costs. There are no pairs at $|u|=1$.

**⟨1⟩QED.** The modulus of the coefficient on the normalised pair in the first term of (3), divided by $4\pi$, tends to $|p-q|/2$ by step 2 and the factor two from normalising the two creators. For $b=|u|$ the sum of squared limits per layer is $\sum_{j=0}^{b-1}(2j+1-b)^2/8=(b^3-b)/24$, counting both orders with half weight. The different layers give orthogonal excited pairs. Steps 3–4 give (2) and the damped comparisons (III) by continuous functional calculus on these finitely many frequencies. Use step 2 for (II).

## 2. The two word algebras

**Inputs.** Use §1 with a faithful signed permutation action. In $\operatorname{Rep}G$ take the site $V$ and (1). For $\mathrm{Vec}_G$ take a finite multiplicity space $R$ with trivial action and an equivariant isometry
$$
             J: V\longrightarrow W=\ell^2(G)\otimes R ,
$$
where $G$ acts by left translation. Choose the smallest positive $\dim R$ admitting this, using the finite irreducible multiplicities. Write $Q=JJ^*$. On $W\otimes W$ use the invariant density
$$
       h^W=(J\otimes J)h(J\otimes J)^*+
                         (4m+1)(1-Q)\otimes1 .                        \tag{4}
$$
Take the graded site $Y=\bigoplus_{g\in G} g\otimes R$. On three consecutive cells use $h^W$ on the **two internal heights with their outgoing multiplicity indices**, as specified below. Use [L3 §2](../tube-paths.md), [F13.1 step 1](../cube-strings.md) and [F23.1](../faithful-spins.md).

**Output PR52.2.** These are Hermitian word densities of ranges two and three on generating sites containing the unit. In both cases the sum over the actual punctures with fixed finite positive multiplicities is the direct sum of spins over $d\in G$, with the corresponding density (1) or (4). The unit puncture is the invariant subspace at seam $1$.

**⟨1⟩1.** The choices exist, and the assertions hold in the representation category.

**Proof.** The regular representation contains every irreducible, giving $J$ at finite multiplicity. For example $V$ with its ordinary basis embedded by $v\mapsto |G|^{-1/2}\sum_g |g\rangle\otimes g^{-1}v$ uses $R$ of dimension $\dim V$. The cube permutation representation has constants and its tensor power enumerating all vertices contains a free orbit by faithfulness, hence a regular representation. Density (1) is invariant. Apply F23.1 steps 1–2. The source grade at seam $d$ is $d^{-1}$.

**⟨1⟩2.** On the graded site use coordinates $w_j=(a_j,t_j)$ on $W$ with $a_j\in G$ and $t_j$ a basis index of $R$. The grade at cell $j$ is $a_j^{-1}a_{j+1}$, with copy $t_j$, and $w_{j+n}=d w_j$.

**Proof.** Apply L3 to $\operatorname{Hom}(d a_0,a_0Y^n)$. All dimension factors of simple grades are one. A basis consists of the indicated path choices with $a_n=d a_0$. L3 items 3 and 5 give the shifted list with wrap and simultaneous left translation with seam conjugation, respectively, as in [F11.1 step 1](../cube-rings.md). Copy indices move with the edge and are unchanged by left translation, by the orthonormal resolution in L3. Each simple occurs as a source with multiplicity $\sum_d\dim\operatorname{Hom}(d,Fp)=\dim Fp$ in this decomposition (its word space can initially be zero). Its multiplicity representation has grade $d$ at seam $d$ by F13.1 step 1. The trivial bundle gives the unit assertion.

**⟨1⟩3.** Every invariant matrix on $w_{j+1},w_{j+2}$ gives a graded word on the three cells starting at $j$, preserving $a_j,a_{j+3}$ and $t_j$. Every graded word effect on $s$ consecutive cells acts as a common spin effect on at most $s+1$ sites in an unwrapped chart.

**Proof.** At fixed endpoints the intervening heights and all outgoing indices are free because every grade has the same positive multiplicity. At initial height $1$ their matrices are exactly those in the block of total degree the final height. Simultaneous left translation to other starting heights is unique and an invariant family gives exactly this block rule. Conversely a graded word has that form at every endpoint pair. Include the last site as a diagonal control for its height and leave its copy index alone. This is the proof of F11.1 step 2 with all the multiplicities retained.

**⟨1⟩QED.** Use (4) in step 3. It commutes with the simultaneous action and is Hermitian. By step 2 the translates give the spin sum including the specified seam. The density at $j$ is indexed by spin site $j+1$, hence a Fourier mode differs by the scalar $e^{-2\pi i u/n}$, which does not affect the tests. The graded site contains every simple. Use step 1 for the other category.

## 3. Spectral control and local preparation

**Inputs.** Use §§1–2 and [PR43.3–4](annular-preparation.md#4-a-fixed-arc-in-the-presence-of-twists), including the buffered crossing input [A44 §1 (R)](../critical-rectangles.md) at $d=\sqrt2$ under [A49.2](../crossing-source.md). Work with the common reference $e_n=-\Lambda_n$ in all labels.

**Output PR52.3.** For either choice in §2 the four tests of PR1 hold on all sufficiently large even rings with $v=4\pi$. The two ray charges are $m/2$ each. The half-turn inequality [PR13 (1)](antipode.md) holds on all sufficiently large even rings for the full unit-puncture word matrices. Its necessity here uses the product and factor conclusion, independently of whether the density has the finite turn in PR10.

**⟨1⟩1.** On $V^{\otimes n}$ over all seams the spectral gap and heat test hold, and both the electric representation on the signed coordinates and the simple bundle of trivial stabiliser representation on each conjugacy class occur at bounded scaled energy.

> **⟨2⟩1.** The gap and heat estimates are those of PR43.4 step 1. Each seam has a unique positive ground vector, fixed by its centraliser, with bounded scaled energy.
>
> **Proof.** At each seam the negative off-diagonal entries of the Hamiltonian include every single-bit flip. Apply the irreducible nonnegative matrix theorem after negating and shifting the Hamiltonian. The normalised positive vector is fixed by all commuting permutations of its basis. The cyclic offsets in PR43.4 step 1 are bounded, and for each cycle one may take the periodic-spin ground for a positive sign or a lowest negative-sign state of [F6.1 (1) and QED](../ising-selection.md) for a negative sign. Thus the ground energies after the common subtraction are bounded. The positive lines over each conjugacy class are permuted without phases.
>
> **⟨2⟩2.** On the identity seam a copy of the $m$-dimensional signed permutation representation lies at bounded scaled energy.
>
> **Proof.** In one chosen layer take its lowest odd vector for the global bit flip, and take all other layers in their even ground. These vectors for the $m$ choices are orthogonal. Use the same one-layer odd vector in each choice. Its energy cost is bounded in the scaled units by F6.1, and its flip sign is minus one. The group permutes these choices with precisely the given signs.
>
> **⟨2⟩QED.** The bundle grading and group actions were identified in §2. For each conjugacy class the transported trivial centraliser line of ⟨2⟩1 is simple, since any invariant graded subspace containing one fibre contains them all. Class inversion in the representation case merely permutes the list. Use ⟨2⟩2 as well.

**⟨1⟩2.** The constituents in step 1 tensor-generate the centre for each of the two categories.

> **⟨2⟩1.** Every grade-one simple is generated by the faithful signed representation.
>
> **Proof.** Products of its matrix coefficients and constants span all functions on $G$. For each fixed $g$ and each $h\ne g$ take a coefficient separating the two, shift and scale to give values one at $g$ and zero at $h$, then multiply over $h$. Each product expands in coefficients of tensor powers. The left translations on the coefficient functions of a representation are quotients of sums of its dual. Thus all irreducibles of the regular representation occur using sums, summands and duals.
>
> **⟨2⟩2.** Every simple over a conjugacy class occurs in the tensor product of its trivial-centraliser bundle with a grade-one representation.
>
> **Proof.** Simples are equivariant graded spaces as in F13.1 step 1 and F23.1 step 1. A bundle on one orbit is obtained by transporting the representation at any chosen point to the other fibres via coset representatives. Subobjects correspond to centraliser subrepresentations by the same transport. Tensoring the trivial line bundle with the regular representation at grade one gives the restriction of the regular representation on each fibre, containing the regular representation of that centraliser.
>
> **⟨2⟩QED.** Apply ⟨2⟩1–2. The tensor products used with grade one are the ordinary diagonal group actions in either convention, by composition of the half-braidings. This establishes the required fixed list of generators without a separate spectrum in every centraliser type.

**⟨1⟩3.** Passing from $V$ to $W$ with (4) preserves the joint gap, common subtraction, generator bound and heat growth.

> **⟨2⟩1.** The subspaces given by the list of sites in $1-Q$ reduce each term. With no such sites the terms are the old terms under $J^{\otimes n}$. With $a\ge1$ such sites the scaled energy is at least $na$ and the heat trace over those sites and the remaining spins for a fixed list and seam is at most
> $$
>      (\dim W)^a e^{-sna}\operatorname{Tr}e^{-sD_{d,n}} .
> $$
>
> **Proof.** The projection commutes with the group, including the seam action. Each bond of the first term in (4) meeting the list vanishes. Identify the other sites with $V$ and omit the inert tensor factors temporarily. Insert an arbitrary fixed unit vector of $V$ at every omitted site as an isometry to the old spin ring. At most $2a$ terms of norm at most $2m$ separate the compressed old Hamiltonian from the retained sum. The scalar penalty $(4m+1)a$ pays this difference with at least $a$ left. Apply the min–max principle to compare ordered energies with the old ones, then restore the multiplicity at most $(\dim W)^a$.
>
> **⟨2⟩QED.** Sum over subsets and use $n\log(1+\dim W\,e^{-sn})\le\dim W/(es)$. Use steps 1–2 on the no-penalty subspaces. The ground is the invariant periodic vector, which by §2 lies in the unit puncture. Reducing the fixed multiplicities to one copy lowers the heat trace and preserves energies in each block. This gives PR1 test 1 for both categories.

**⟨1⟩4.** PR1 (I) holds for all word effects on every fixed proper arc.

**Proof.** Lift represented effects to word effects by zero on unrepresented blocks. In the representation case they are invariant spin effects on the chart by F23.1. In the graded case apply §2 step 3 and compress by the tensor power of $J$ on that segment. This leaves an effect on an arc enlarged by at most one site, common to every seam, with the original vacuum probability. Recut with the twist outside a slightly larger proper arc by §2. If the vacuum probabilities vanish, PR43.4 (7) gives vanishing band compressions on every spin seam. By step 3 the same holds on the new joint sum, since each fixed band eventually sees only the no-penalty subspaces. Apply [PR2 V2](vacuum.md#2-the-test-on-a-sequence) and [PR3 M2](overlap.md#2-a-test-on-finite-chains), using step 3 for the smaller-time heat bound. No claim about multiplication of arbitrary compressed matrices is required.

**⟨1⟩5.** The energy tests and the two charges have the stated values.

**Proof.** The mode calculations of §1 hold on the no-penalty spaces by step 3, including the harmless shift of indices of §2. For $K<n$ they give the entire compressed bounds. For $K\ge n$ use the full norm bound $C_m n^2$ of the fixed sum and common subtraction. The vacuum mode and heat outputs remain in the no-penalty space and in the unit copy since the densities are word operations. Use (2) at the two second harmonics in [PR1 §3 (7)](principle.md#3-one-positive-time-comparison), with step 4 and the spectral test. Indeed §1 steps 3–4 put each limiting mass there at energy $8\pi$, giving $2(m/24)(8-2)=m/2$ on each ray.

**⟨1⟩6.** The half-turn bound follows.

**Proof.** By steps 1–5 use PR1 §2. In [PR12 B1 steps 4–5](shared.md) the only preliminary inputs used to deduce the overlap from (I) are the spectral controls, the ordered comparison, locality, and factor and separated-product results. Here PR1 supplies them, with [PR5 P3](separation.md#3-multiplication-on-separated-arcs) for the product comparison on the unit sector. In particular every weak tensor cluster point of bounded effects on separated arcs gives the two limits of PR12 (4) on slightly enlarged separated arcs, with faithful multiplication there. Thus PR12 step 3 excludes a common bit, and PR13 step 1 gives the assertion.

**⟨1⟩QED.** Steps 1–5 prove the four tests. Apply PR1 §2 on joint subsequences for the physical word and regular height nets with their own oriented inclusion, products, sectors and actual time. Step 6 gives the claimed finite test.

## 4. When are spare states unnecessary?

**Inputs.** Use the graded case of §2. A free cube action means that each vertex has trivial stabiliser.

**Output PR52.4.** With a free action one can use (4) without a penalty space. The graded site then has $2^m/|G|$ copies of each simple, one in the simply transitive case. Every finite nontrivial $2$-group has such a **free** action for some finite $m$.

**⟨1⟩1.** A free action identifies the vertex set equivariantly with a disjoint union of regular orbits.

**Proof.** Choose one basepoint in each orbit. Its images by the group give distinct vertices and exhaust that orbit. This makes $J$ unitary for the stated number of copies, minimal by dimension.

**⟨1⟩2.** For a $2$-group take a signed permutation module for each involution $h$, induced from the nontrivial sign of $\langle h\rangle$. In their direct sum every involution fixes some coordinate with negative sign.

**Proof.** Use coset representatives for $G/\langle h\rangle$ including $1$. Left multiplication permutes these cosets, with the sign given by the residual element of $\langle h\rangle$ after taking the new representative. This gives a group action by the uniqueness of that factorisation. The identity coset has sign minus under $h$.

**⟨1⟩QED.** No involution fixes a cube vertex by step 2. Every nontrivial stabiliser in a finite $2$-group contains an involution by taking a power of a nonidentity element. Use step 1.

**Scope.** No assumption of an odd number of bits is needed here. Choosing a smaller faithful action can lower the cost. The construction uses only the finite action, the two fixed local matrices and the equivariant embedding. It treats untwisted input categories. It does not address a nontrivial associator on graded spaces or identify marked operations across different extractions.
