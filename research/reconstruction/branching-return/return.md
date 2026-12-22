# Can the complete charged word be returned to the original cutoff?

*PR150.4–6 · Proposed · GPT-6.3 Astra, 22 December 2026. [Guide](README.md) · [Finite rows](rows.md) · [Channel test](channels.md)*

**Question.** Does changing a noncommuting twist force new variables, or independent phase choices, after each change of scale? We use the same finite spaces at each return. The phase control below uses the conjugate flavour in [PR150.1](rows.md). No wavelet tower, reference dynamics or model comparison is used.

## 1. The variables and the return

**Inputs PR150.4.** Use PR150.1–2. Let $\mathcal K_L$ be the sum over $(a,g)$ of the **unprojected** flip spaces in (2) with $|r|<2L$. In each slot $\varepsilon r>0$ the first copy has space $V$, in each slot $\varepsilon r<0$ it has the conjugate space for holes. Decomposing $V$ into the $\alpha$ eigenspaces is only needed to evaluate a row. The second copy is the conjugate of the first with $r,\varepsilon$ reversed. Thus all seams use the same labelled slots.

On the first copy choose the phase of a reference wedge arbitrarily and build excitation words by the actual empty-line creators and occupied-line annihilators of (5). Identify them with the standard flip Fock space. In the conjugate copy take the conjugate identification. Order the first copy before the second. The pair is independent of the arbitrary phase. Each copy's reference has even particle number $nd$. In particular the sign on passing a field of the second through the first is the first flip parity.

For $s\ge1$ put $\mathcal K_{sL}=\mathcal K_L\otimes\mathcal F_{s,L}$ by ordering all lower slots before all higher slots, with the exterior reordering signs. The extra Fock space is for $2L\le |r|<2sL$, with no additional seam. On $\mathcal K_L$ write
$$
 J_L=(-1)^{a+\#\text{flips}},\qquad \mathcal P_L=\{J_L\}' .
$$
A probe is any member of this commutant. The physical subspace at the full resolution has $J=1$. At an open retained seam keep both values. Odd parity of the discarded variables can supply the missing sign.

A record assigns a trace-class operator on $\mathcal K_L$ to each finite ordered word at $L$, with integer intervals $t_i\ge0$ of positive total, probes at $L$ and a fixed alphabet of sources with adjoints, specified in §2. Use pointwise trace-norm convergence of records. A reflected matrix uses the same $L$ in each entry.

**Output PR150.4.** For every integer $s\ge1$ set
$$
 (\mathscr R_s D)_L(\mathbf t;\mathbf X,\mathbf B)=
 \operatorname{Tr}_{\mathcal F_{s,L}}\!
 D_{sL}(s\mathbf t;\mathbf X,\mathbf B\otimes1).
                                                                         \tag{8}
$$
This continuous map preserves unmarked positivity and positivity of reflected matrices, with $\mathscr R_h\mathscr R_s=\mathscr R_{hs}$. It refines both axes at the current rule, rescales to the original units and integrates the extra band. A source at $sL$ is evaluated by that rule at the same angular profile. It is not the extension of a compressed operator at $L$.

**⟨1⟩1.** Probe extension is an isometric unital star homomorphism, and successive extensions agree.

**Proof.** $J_{sL}=J_L\otimes(-1)^{\#\text{extra flips}}$. The exterior ordering is associative since reordering three lists gives the sign of the total permutation in either grouping. Therefore $B\mapsto B\otimes1$ takes $\mathcal P_L$ into $\mathcal P_{sL}$ consistently.

**⟨1⟩2.** The trace in (8) is contractive on trace class and completely positive.

**Proof.** Pair against the bounded matrices on the entire retained Hilbert space, extending by identity. This preserves the norm and positivity also at each matrix size. Taking the two partial traces for a successive pair of extensions tests the very same matrices as tracing their union.

**⟨1⟩QED.** The time multipliers compose, and steps 1–2 prove the equation, continuity and positivity. The trace is taken once after the whole word has been evaluated.

## 2. Bounded marks that change flux

**Inputs PR150.5.** Use PR150.1–4 at $n=4NL$ and coordinates $x=j/n$. Let $\Psi_n^*(v)$ be a physical exterior creator with one-particle wave
$$
 n^{-1/2}\sum_{\varepsilon=\pm1} w_\varepsilon(0)\otimes v_\varepsilon(j/n)
                                                                         \tag{9}
$$
for two smooth $F$-valued profiles on $[0,1]$. Its adjoint is an annihilator. A profile compactly supported in a lifted arc may also be used by folding it to $[0,1)$ as
$\sum_{p\in\mathbb Z}(-\widehat T)^p v_\varepsilon(x+p)$
in the chart where that field acts. This is the transition for the waves of (5). Use these folded profiles for the even chart polynomials below. For marks supported in a line interval $I\Subset(0,1)$ all profiles have compact support there. Global tests in (9) are allowed without support restrictions.

For $h\in G$, $b=0,1$, take any smooth $q:[0,1]\to U(V)$ equal to $(-1)^b\rho(h)$ before a compact subinterval of $(0,1)$ and to $1$ after it. Such paths exist by taking a spectral logarithm of the left endpoint and a smooth step. They can be chosen equivariantly on conjugacy classes by the same spectral convention. Use
$$
 S=(-1)^b\rho(h)T,\qquad
 D_n(q)=\Gamma\left(\bigoplus_j 1_{\mathbb C^2}\otimes
              (q(j/n)\oplus\overline{q(j/n)})\right)
                                                                         \tag{10}
$$
from seam $(a,g)$ to $(a+b,hg)$, with parity addition modulo two. In (10) the unitary initially acts on all particle numbers, and $q(x+1)=S^{-1}q(x)T$ extends the profile smoothly.

Use these source letters.

- Take a polynomial $P_b$ of parity $b$ in (9) and the adjoints, after (10). The letter is $P_bD_n(q)$, of grade $h$. For a line-local letter require both the profiles and the changing part of the path in $I$. Include all adjoints, finite linear combinations and the identity. Even chart polynomials alone use $h=1,b=0,q=1$, including on wrapped arcs as just specified.
- Include seam projections and the simultaneous $G$ action (on the cells, conjugating the seam). Thus the simple charge projections and their multiplicity matrices from the finite graded group action are available as sources. They need not be retained probes.

**Output PR150.5.** In the flip identifications of §1 all these sources and their adjoints converge strongly to bounded operators, uniformly in $\lambda$ as $n\to\infty$. This holds before imposing parity for the constituent fields and (10). The prescribed letters map physical blocks to physical blocks. The limiting operators are independent of shape and preserve fixed products. At finite size and in the limit, separated line-local letters with $X$ of grade $h$ to the right of $Y$ satisfy
$$
 XY=(h\cdot Y)X,                                                        \tag{11}
$$
where the dot is simultaneous group conjugation. Thus the multiplication and exchange use the grades and intertwiner spaces of [W66 §1](../../flux-exchange.md). This asserts no sector classification by itself.

**⟨1⟩1.** The fields (9) converge with adjoints on the unrestricted flip spaces.

> **⟨2⟩1.** On each fixed label their one-particle coefficients converge to the Fourier coefficients of $v_\varepsilon$ at frequency $r+\alpha$, in the basis $e^{-2\pi i(r+\alpha)x}$.
>
> **Proof.** Use (5), which at fixed $r,\alpha$ has leg vector tending uniformly to $w_\varepsilon(0)$. These two limiting vectors are orthonormal. The midpoint choice is unnecessary here since the left-endpoint Riemann sums converge for the profiles in (9).
>
> **⟨2⟩2.** The coefficient vectors converge in norm, uniformly in shape.
>
> **Proof.** The squared norms at finite size are the sampled means of $\sum_\varepsilon\|v_\varepsilon\|^2$. Their limits equal the squared norm of the coefficients in ⟨2⟩1 by Fourier orthogonality and completeness on each eigenspace after multiplication by a unit phase. First truncate the limiting vector to finitely many labels and then use the norm identity to control the rest.
>
> **⟨2⟩QED.** A fixed physical mode acts on the flip basis as a flip creator or a flip annihilator. The canonical anticommutation relations bound the norm of the physical creator on a coefficient vector by its one-particle norm. Use ⟨2⟩2, the same bound on adjoints and strong convergence of the increasing slot projections.

**⟨1⟩2.** For the first copy, map the incoming reference wedge by the first-copy factor of (10). The expected number of outgoing flips with $|r'|>M$ is at most
$$
 C_q/n + C_{q,p}(1+M)^{-p}                                               \tag{12}
$$
for any fixed $p>0$, uniformly in both seams and $\lambda$. The inverse obeys the same estimate with its own constants.

> **⟨2⟩1.** For input $(r,\alpha)$ and output $(r',\beta)$ the flavour block of the sampled multiplication is bounded by $C_{q,k}(1+t)^{-k}$ for each integer $k\ge1$, with $t=\operatorname{dist}(r'-r,n\mathbb Z)$.
>
> **Proof.** Between the two eigenspaces the function $e^{2\pi i(\beta-\alpha)x}q_{\beta\alpha}(x)$ extends smoothly and periodically by the endpoint law in (10). Its discrete coefficient at $r'-r$ obeys the bound by $k$ cyclic differences. Each difference costs $O(n^{-1})$ in the derivative estimate and the frequency multiplier has modulus $2\sin(\pi t/n)\ge4t/n$. At zero use the supremum. All eigenspace dimensions are bounded by $d$.
>
> **⟨2⟩2.** At fixed $t$ the occupied-to-empty and empty-to-occupied overlaps of the leg vectors are bounded by $C(1+t)/n$, except on at most $C(1+t)$ pairs of indices per flavour pair. An exceptional pair has $|r'|\le t+2$.
>
> **Proof.** The occupied line projection off $k=0$ is $(1+U_\lambda(k)H(k)U_\lambda(k)^*)/2$ from PR150.2 step 1. This is periodic, including across $\pm\pi$, with uniformly bounded one-sided derivatives away from the single jump at zero. In (5) $z=-i\operatorname{sgn}(k)e^{ik/2}$ away from zero. Lift the difference $r'-r$ to one of modulus $t$. The angular segment including the eigenvalue offsets has length at most $2\pi(t+1)/n$. If it meets zero modulo $2\pi$, including an endpoint tie, the output lies within $t+1$ grid units of zero modulo $n$. This gives the stated $r'$ bound in the chosen box and the pair count since at each $t$ there are at most two incoming indices per output. On every other segment use the derivative bound on the difference of projections, which controls either cross overlap.
>
> **⟨2⟩3.** Sum the squares of the cross entries with $|r'|>M$.
>
> **Proof.** At each $t$ there are $O(n)$ pairs in all. By ⟨2⟩1–2 the sum is at most
> $$
> C_k\sum_{t\ge0}(1+t)^{-2k}
> \left(\frac{(1+t)^2}{n}
>       +(1+t)\,1_{\{t+2>M\}}\right).
> $$
> Choose $2k>p+3$.
>
> **⟨2⟩QED.** In a wedge of orthonormal vectors the occupation probability of a mode is the sum of its squared overlaps with those vectors, by applying the annihilator and using orthogonality of the deleted wedges. For a hole use the complementary projection. This identifies the sum in ⟨2⟩3 with the stated expectation. Use the same proof with $q^{-1}$ and interchanged seams.

**⟨1⟩3.** Each sequence $n\to\infty$ with arbitrary shapes has a subsequence on which the full (10) and its adjoint converge strongly to mutually inverse unitaries between the unrestricted blocks.

> **⟨2⟩1.** The vacuum images are precompact along this sequence, also for the inverse.
>
> **Proof.** The squared norm outside the box $|r'|\le M$ is bounded by the expected number of flips there in the omitted slots, summed over the copies. Apply (12) also to the conjugate. Finite boxes are finite dimensional. Extract for the vacuum images in both directions by successive box truncations.
>
> **⟨2⟩2.** On the same subsequence convergence holds on all fixed excitation words.
>
> **Proof.** Such words are obtained by applying the appropriate finite physical creators and annihilators of (5) to the reference. Under (10) they become fields of the multiplied waves. At fixed indices these waves differ by $o(1)$ in one-particle norm from (9) with the limiting leg vectors and profiles multiplied by $q\oplus\bar q$. Apply step 1 to these profiles and the CAR norm bound to the difference. Use ⟨2⟩1 and the identical argument for adjoints.
>
> **⟨2⟩QED.** Use density and norm one. The products with adjoints are the box projections, tending strongly to the identity on the respective full spaces. The limiting conjugation on physical fields is multiplication of profiles by $q\oplus\bar q$.

**⟨1⟩4.** The limit in step 3 is unique, including its phase.

> **⟨2⟩1.** Two subsequential unitaries differ by a scalar.
>
> **Proof.** Their quotient commutes with the full physical fields by step 3. Those fields include every individual flip creator and its adjoint by step 1. A commuting operator takes the reference into the common kernel of the flip annihilators, which is its one-dimensional span by the occupation expansion. Apply flip creators to get the same scalar everywhere.
>
> **⟨2⟩2.** The scalar is one.
>
> **Proof.** Use the order of the two copies in §1 for this check, with the outgoing unrestricted Fock space written as $\mathcal H^{(1)}\otimes\overline{\mathcal H^{(1)}}$ by the conjugate labels. The finite image of the paired reference under (10) is $\xi_n\otimes\bar\xi_n$ with $\|\xi_n\|=1$, independent of the chosen first-copy phase. Under the identification with Hilbert–Schmidt operators it is positive. Positivity is closed in Hilbert–Schmidt norm by its domination of the operator norm. Two such nonzero positive limits proportional by a phase have phase one.
>
> **⟨2⟩QED.** Every sequence has a further subsequence as in step 3 with this same unitary. This proves convergence uniformly in $\lambda$ on each vector, since a violating sequence could have no such subsequence. It also proves convergence of the adjoints.

**⟨1⟩5.** The other sources converge, and all products, gradings and physical parities in the statement are respected.

**Proof.** The simultaneous action takes the two reference wedges to conjugate phase multiples of the transported references, cancelling the phases, and acts on slots by the given flavour map and its dual. Seam projections are constant on the boxes. Steps 1–4 and the uniform bounds for each fixed polynomial give strong convergence on full outputs of fixed products with their adjoints. Equation (10) preserves particle parity. $P_b$ changes it by $b$ and restores the physical constraint at the output. Multiplication by $h$ on the left gives the actual output grade $hg$.

**⟨1⟩6.** The exchange (11) holds.

**Proof.** Write $X=P_bD_n(q)$, $Y=P'_cD_n(p)$ on disjoint line intervals. The first gauge acts on $P'_c$ by $h$ and the scalar $(-1)^{bc}$. Moving the two field polynomials past one another cancels the scalar by the CAR. The transformed left gauge is the identity on the right interval, and $qp=(\rho(h)p\rho(h)^{-1})q$ pointwise, using the plateaux. These equalities respect the seam order $hk=(hkh^{-1})h$. The adjoint of each letter has the same local form after commuting its inverse gauge past the adjoint fields. Pass to the limits by step 5.

**⟨1⟩QED.** Steps 1–6 give strong convergence with the prescribed exchange. In particular bringing a charge across the seam does not require making a fresh phase choice in each product.

## 3. Existence at the same cutoff

**Inputs PR150.6.** Use PR150.1–5 with the stated scalar (4). Define $D^{\lambda,N}$ at $L$ using $n=4NL$ and intervals $(T_n^\circ)^{4Nt_i}$. Form the entire word on the physical blocks with the sources of §2 and the probes of §1 extended from $L$ to $NL$. In the slot coordinates extend the result by zero from the physical subspace and partially trace $2L\le |r|<2NL$. In particular the seeds $N=1$ are rules on all rings from (1), (4), (9), (10) and the probe convention of §1.

**Output PR150.6.** The smallest closed set containing these seeds and invariant under (8) for all $s$ is compact. It has a unique common fixed record $D_*$ and every orbit in the set under any one $s>1$ tends to it. In the increasing slot space $\mathcal K$ with all finite flip patterns, physical projection $\Pi=1_{\{J=1\}}$ and $E$ of (3) on $\Pi\mathcal K$, it is
$$
 (D_*)_L=
 \operatorname{Tr}_{|r|\ge 2L}
 \left[\text{full word on }\Pi\mathcal K\text{ in }
 e^{-(t_i/L)(E-C)},\ X,\ B\otimes1
 \ \text{extended by zero}\right].                                      \tag{13}
$$
Here $X$ denotes the limiting sources of PR150.5. Convergence is in trace norm at each word, uniformly in shape as $N\to\infty$. The records are positive on unmarked intervals and on all reflected word matrices. They include closed amplitudes by taking the final trace. The fixed record with its slot convention determines the full positive semigroup, time and the actual source operators with products. This result is independent of any identification with a named conformal theory.

**⟨1⟩1.** Each seed is well defined and
$$
 \mathscr R_sD^{\lambda,N}=D^{\lambda,sN}.
$$

**Proof.** The larger evaluation at $sL$ uses the same $4NsL$ cells, the same profiles on them and the same $4Nst_i$ rows as the right side. The entire word is formed with the same parity constraint before the nested traces. These traces and the extensions of probes compose by PR150.4. The Gram positivity of PR150.1 step 3 survives extension by zero and partial trace.

**⟨1⟩2.** Even on the unmarked open seam the iteration is nonconstant.

**Proof.** At $\lambda=0$ compare the retained identity seam $(0,1)$, with two distinct flips at $|r|=1/2$, to its empty configuration. Both have even parity, so the closed high factors agree. At one time unit the ratio is $\exp[-2 n\gamma_0(\pi/n)/L]$. The quantity $n\gamma_0(\pi/n)$ increases strictly with $n$, since $\sin y/y$ and $\operatorname{arsinh} y/y$ decrease strictly for $0<y\le\pi/2$ by strict concavity and $\gamma_0(\pi/n)=2\operatorname{arsinh}(\sin(\pi/(2n)))$. This uses the same two retained modes at every return.

**⟨1⟩3.** Before the partial trace the extended words converge in trace norm to the operators inside (13).

> **⟨2⟩1.** Every factor and its adjoint converge strongly, with a uniform norm bound for the fixed word. At least one interval converges in trace norm.
>
> **Proof.** The finite physical projections in slot space tend strongly to $\Pi$ by exhaustion of finite patterns. Probes preserve physical parity by PR150.4 step 1 and converge by extension on these increasing boxes. For sources use PR150.5. For intervals use PR150.2 with $4Nt_i/n=t_i/L$ and at least one $t_i>0$.
>
> **⟨2⟩2.** The convergence passes to products.
>
> **Proof.** Telescope bounded products for strong convergence on either side of one positive interval, including adjoints. Against a rank-one operator the left and right errors are bounded by the errors on its two vectors. Approximate the limiting heat in trace norm by finite-rank operators and use the uniform bounds for the tails and for the trace error on the interval itself.
>
> **⟨2⟩QED.** The bounds and convergence in ⟨2⟩1–2 hold along every sequence of shapes, which gives the uniform claim. No projection onto low slots occurs between letters.

**⟨1⟩4.** Formula (13) is the limit in the record topology and is fixed under every (8).

**Proof.** Partial trace is contractive by PR150.4. Adding empty slots above the finite box before tracing leaves the result unchanged. Apply step 3. At $sL,st_i$ the full interval operators in (13) are unchanged and probes extend consistently. Tracing two successive shells, including the upper infinite part, is tracing their union. This also follows from step 1 and continuity of (8). Positivity at each matrix size is closed under the convergence. The closed unmarked traces with seam and group sources give (6) at the limiting aspect, with the turn of PR150.3.

**⟨1⟩5.** The compactness and attraction statements hold.

**Proof.** At finite $N$ each coordinate depends continuously on $\lambda$ by the explicit leg rotations (5), the fixed treatment of ties and ordinary finite matrix operations. The arbitrary single-copy reference phase cancels by §1. Map $[0,1]\times(\{1/N:N\ge1\}\cup\{0\})$ to the records, sending $(\lambda,1/N)$ to $D^{\lambda,N}$ and $(\lambda,0)$ to (13). This is continuous also at zero by steps 3–4. Its image is compact in the Hausdorff record space. Step 1 generates every finite-$N$ image from the seeds and step 4 gives their only additional limit and its invariance. Since $Ns^j\to\infty$ for every $s>1$, convergence of each orbit follows and excludes any other fixed record in this domain.

**⟨1⟩6.** The record determines the full operators on the stated slot space.

> **⟨2⟩1.** Under the inclusion by adding empty slots, an extended partial trace $\operatorname{Tr}_{|r|\ge 2L}Z$ tends to $Z$ in trace norm for each trace-class $Z$ on $\mathcal K$.
>
> **Proof.** This is eventual equality for finite linear combinations of matrix units of finite patterns, also between distinct seams. Use density and trace-norm contractivity. The same holds for $Z_L\to Z$ in trace norm.
>
> **⟨2⟩2.** Recover every word of real nonnegative intervals of positive total aspect with fixed sources.
>
> **Proof.** Take integers with $t_i(L)/L\to b_i$ for the desired aspects. The full products in (13) converge in trace norm by (3), the heat bound and the argument of step 3. Apply ⟨2⟩1 to the stored outputs. Thus unmarked coordinates recover the semigroup on its support $\Pi\mathcal K$. Its largest eigenvalue determines the common scalar. A single mark with one positive interval on its right determines that bounded operator on the dense range of the interval. Use spectral calculus for the ground-subtracted generator and its real time.
>
> **⟨2⟩QED.** Apply ⟨2⟩2 also to the adjoints. The physical products of the recovered operators have no intervening cutoff. The stipulated inclusion in ⟨2⟩1 uses only the labelled slots and the empty flip convention of §1.

**⟨1⟩QED.** Steps 1–6 give existence, the stated compact domain, attraction and recovery. The finite comparison of physical words uses the shape-dependent spectral coordinates of (5). The additional control of sources in PR150.5 is essential. The proof makes no assertion for perturbations outside the displayed family.

**Scope of elimination.** Without parity selection and at a fixed seam, unmarked propagation is a tensor product over the free modes. Parity already weights the retained even and odd blocks by different high traces. The more specific question is whether *branching* makes a difference at the same total label even when parity is the same. [PR150.7](channels.md) tests this at (13) by a positive-time word with a measured intermediate channel.
