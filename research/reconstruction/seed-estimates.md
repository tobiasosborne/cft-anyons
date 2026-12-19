# What propagates in the two-orientation trial?

*19 December 2026. PR62, by GPT-6.3 Astra. Proposed.*

The [PR61 interaction](interaction-seed.md) gives a bounded second scaled unit energy. Here the **first** charge harmonic tests whether a whole list of momentum sectors carries weight at positive scaled energy. If this test fails there is a projection readable on opposite sides in the vacuum with vanishing disagreement. With a uniform scaled unit gap the resulting spectral bounds hold without any further heat, preparation or wave assumption.

For a separate puncture estimate use the grading in §3. The level-six $SU(3)$ fusion rules in §4 give a case with no orientation multiplicities on the single strand. In that case the grading excludes zero energies in a family of noninvertible punctures. Its flux trial gives an upper energy bound in different, invertible punctures. Section 5 illustrates why a propagating conserved charge alone cannot establish reconstruction.

## 1. Ordering the structure factors

**Inputs.** Use [PR61 §§1–4](interaction-seed.md) at every large even $N$, with $M=2N$ fine strands, and assume the **unit** top is simple. Keep its unit vector $\Omega$, state $\omega$, one-strand shift $U$, charges $q_i$, $C_j=q_{2j}+q_{2j+1}$, Fourier sums $C(m)$, and
$$
             s_m=\|C(m)\Omega\|^2,\qquad
             \widehat q(m)=\sum_{j=0}^{M-1}e^{2\pi i m j/M}q_j .
$$
The dependence on $N$ is implicit. Use the turns of [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer) and their inverse unit row of [A60.1](../cup-pressure.md). The charge operators are word observables preserving the puncture. No commutation of $C_j$ individually with the Hamiltonian is assumed.

**Output PR62.1.** At each such size,
$$
 0\le s_1\le s_2\le\cdots\le s_{N/2},\qquad
 s_m\le m^2 s_1\quad(m\in\mathbb Z),\qquad
 \|\widehat q(m)\Omega\|^2\le2 m^2 s_1\quad (|m|\le M/4).             \tag{1}
$$
In particular $s_1\le \pi\sqrt{\|J\|}$ uniformly.

**⟨1⟩1.** At microscopic time $T_0>0$ the unnormalised unit heat correlation of $C_0,C_l$ for $1\le l<N$ is a mesh limit of negative sums of the form
$$
                  -\sum_{a,b} b_{ab}\,\lambda_a^{l-1}
                                           \lambda_b^{N-l-1},
             \qquad b_{ab}\ge0,\quad\lambda_a,\lambda_b\ge0 ,         \tag{2}
$$
where the list and coefficients at a mesh are independent of $l$.

> **⟨2⟩1.** In the checkerboard of PR10 T-A step 2 put the two charges in place of their respective internal gates at one fixed time row. Split the crossed layers at their positive square roots. The rotated unmarked period is positive and each of the identical marked periods is skew-adjoint.
>
> **Proof.** By PR61 (2) both turned layers for gates $1+\epsilon T$ are positive. Recut the transverse circle away from the insertion row. The charge replaces a gate in the sandwiched layer by the turn of $C=q\otimes1+1\otimes q$. Its turn $v R^*-R v^*$ from PR61.3 step 1 is skew-adjoint. The remaining gates in this layer are on disjoint pairs, hence commute with this one and are Hermitian. The identical outer half layers preserve the claimed adjoint properties.
>
> **⟨2⟩2.** The trace of the product in each turned puncture has form (2).
>
> **Proof.** In an orthonormal eigenbasis of the unmarked sandwich insert the two marked matrices. The two opposite entries multiply to minus the squared modulus. This also handles adjacent marks, with zeroth power the identity.
>
> **⟨2⟩QED.** The inverse unit row has positive weights $d_z/\mathcal D$. Apply [A52.1](../turned-ring.md#1-changing-the-direction-of-the-trace) before the mesh limit. In the direct reading the modified time period tends to the product of the two disjoint charges, and all other periods give the heat at $T_0$ as in [PR27.1 step 2](channel-response.md#1-adding-the-fluctuations). The number of marked gates stays two.

**⟨1⟩2.** For $k=2\pi m/N$ the sum of the negatives of these correlations weighted by $1-\cos(kl)$ is nondecreasing in $1-\cos k$.

**Proof.** For a nonzero eigenvalue pair divide out $\max(\lambda_a,\lambda_b)^{N-2}$. Reverse $l$ to $N-l$ if needed so the remaining power is $u^{l-1}$ with $0\le u\le1$. For $u<1$ the geometric sum is
$$
    \sum_{l=1}^{N-1}u^{l-1}(1-\cos(kl))
     =\frac{(1-u^N)(1+u)(1-\cos k)}
            {(1-u)((1-u)^2+2u(1-\cos k))}.
$$
This is increasing in $1-\cos k$ for the given frequencies. For $u=1$ the sum is zero for $k=0$ modulo $2\pi$ and $N$ otherwise. Two zero eigenvalues contribute zero for $N>2$. Sum with the nonnegative weights of (2) and pass to the limit.

**⟨1⟩3.** The first two bounds of (1) hold.

**Proof.** Divide by the unit trace and send $T_0\to\infty$ at fixed size, using simplicity. In particular $\omega(C_0 C_l)\le0$ for $l\ne0$. All $C_j$ commute, the ground state is shift invariant and $Q\Omega=0$ by PR61 (5). Consequently
$$
          s_m=-N\sum_{l=1}^{N-1}(1-\cos(kl))\,\omega(C_0 C_l).
$$
Apply step 2 and $1-\cos(m x)\le m^2(1-\cos x)$.

**⟨1⟩QED.** For $z=e^{2\pi i m/M}$,
$$
         C(m)=\tfrac12(1+z^{-1})\widehat q(m)
                       +\tfrac12(1-z^{-1})\widehat q(m+N).
$$
The two outputs are orthogonal by their one-strand shift characters. The first coefficient has squared modulus at least $1/2$ for the indicated $m$. Use step 3. Finally $s_{-1}=s_1$ by commutativity. The measure in PR61 (8)–(9) at $m=1$ has mass $2s_1$, no atom at zero, inverse moment at most one and first moment at most $4\pi^2\|J\|$. Apply Cauchy–Schwarz.

## 2. A repeated vacuum bit or a tower of unit excitations

**Inputs.** Keep §1. Fix any open arc $I$ shorter than half the ring, of strictly positive length. The half-turn $\alpha_N$ on the unit ring is conjugation by $U^N$, exactly $N/2$ whole cells. Use [PR67.4](thermal-preparation.md#4-a-bit-shared-in-the-vacuum) only for the assertion with a gap. The ramp is a local twist as in [Tasaki, Fig. 1, p. 3](https://arxiv.org/pdf/1708.05186#page=3).

**Output PR62.2.** On any subsequence with $s_1\to0$, a further subsequence has word projections $P_N$ in $I$ with
$$
   \omega(P_N)\to p\in(0,1),\qquad
            \omega(P_N(1-\alpha_N(P_N)))\to0 .                       \tag{3}
$$
If the second scaled energy in the unit puncture is bounded below by a uniform $g>0$, then $s_1\ge s_*>0$ eventually. Whenever this last structure-factor bound holds, for both signs of each $1\le m\le N/2$,
$$
    \left\|1_{[c,\,C m^2]}(D_N)\,C(\pm m)\Omega\right\|^2
                      \ge s_*/2                                      \tag{4}
$$
with fixed $c,C>0$. These are unit states in distinct whole-cell momenta, identifying the two signs at $N/2$. In particular there are at least $1+\lfloor\sqrt{E/C}\rfloor$ unit levels through scaled energy $E$ when $\sqrt{E/C}\le N/2$. A fixed positive unscaled gap above any bounded number of levels is incompatible with a uniform simple scaled unit gap here.

**⟨1⟩1.** Choose the coordinate origin away from the closure of $I$ and a smooth real lift $F$ with $F(x+1)=F(x)+1$ which increases from zero to one inside a compact subarc of $I$, constant elsewhere on $[0,1]$. Put
$$
       W=\exp\left(2\pi i\sum_{j=0}^{M-1}F(j/M)q_j\right).
$$
Then $W$ belongs to the unit word algebra of $I$ for large sizes. Along $s_1\to0$,
$$
       \sup_{0\le l\le M}
              \|(U^l W U^{-l}-(-1)^l W)\Omega\|\longrightarrow0.     \tag{5}
$$

> **⟨2⟩1.** For $0\le y\le1$ let $f_y(x)=F(x-y)-F(x)$. Uniformly for these $y$,
> $$
>             \left\|\sum_j f_y(j/M)q_j\Omega\right\|\longrightarrow0.
> $$
>
> **Proof.** The periodic functions $f_y$ have uniformly rapidly decreasing Fourier coefficients by smoothness of $F(x)-x$. The constant part acts by $Q$, which kills the ground. Sum the remaining coefficients through $|m|\le M/4$ against (1) to obtain a bound $C_F\sqrt{s_1}$. On the rest use $\|\widehat q(m)\|\le M/2$ including aliases. The tail tends to zero.
>
> **⟨2⟩QED.** At each wrapped strand in the translation use $F(x+1)=F(x)+1$. This contributes $-1$ on that strand by $q^2=1/4$. The $l$ signs give $(-1)^l$. For the remaining phase use $y=l/M$, commutation of all $q_j$, and $|e^{it}-1|\le |t|$ in spectral calculus. The same scalar sign outside the ramp shows locality after padding by at most one cell at the ends. One may centre the construction at any whole-cell boundary by shift invariance, with the fixed arc chosen with clearance.

**⟨1⟩2.** Equation (5) gives (3).

> **⟨2⟩1.** $\omega(W)\to0$ and $\|(W-\alpha_N(W))\Omega\|\to0$.
>
> **Proof.** Use $l=1$ and invariance for the first claim. For the second use $l=N$ with $N$ even.
>
> **⟨2⟩2.** The two unitaries have a joint law on the product of unit circles in the vacuum. Any weak subsequential limit lies on the diagonal, with nonconstant marginal.
>
> **Proof.** The supports are disjoint so the spectral measures commute. The integral of the squared distance between their values tends to zero by ⟨2⟩1, and the first moment of the marginal tends to zero. A point mass on the unit circle cannot have first moment zero.
>
> **⟨2⟩QED.** Extract a limit by compactness, choose a circular arc whose endpoints have zero marginal mass and whose probability is strictly between zero and one, and take its spectral projection for $W$. Such an arc exists by separating two distinct support points and avoiding the at most countable atom set. Joint weak convergence on these continuity sets gives (3).

**⟨1⟩3.** Under the uniform unit gap, $s_1$ stays bounded below.

**Proof.** A sequence tending to zero would have the projections in step 2. PR67.4 applies with a fixed separation since $I$ is shorter than half a turn. In (3) the limiting covariance and both variances are $p(1-p)>0$, violating its strict contraction. Neither thermal uniformity nor any nonunit gap is needed.

**⟨1⟩4.** Formula (4) holds if $s_1\ge s_*$.

**Proof.** The two spectral measures have individual masses $s_m\ge s_*$ by §1. For either measure use the summed bounds PR61 (8)–(9). The mass below $c$ is at most $c$ and the mass above $C m^2$ is at most $4\pi^2\|J\|/C$. Choose $c=s_*/4$ and $C\ge16\pi^2\|J\|/s_*$, increasing $C$ to exceed $c$.

**⟨1⟩QED.** The ground is an eigenvector of $U^2$, and the outputs for distinct cell harmonics have its eigenvalue multiplied by distinct $N$th roots of unity. Spectral projections commute with this shift. Use steps 3–4 and count the positive indices through $\sqrt{E/C}$, together with the ground. For any proposed bounded number of levels, fix a larger count before taking $N$ to infinity. The corresponding microscopic upper energies are $O(1/N)$. Steps 1–2 give the other alternative.

## 3. A categorical flux when the signs give a grading

**Inputs.** Use PR61 §§1–4. In addition suppose that there is a unitary tensor automorphism $\chi$ of the identity acting on all of $V$ by the scalar $e^{i\theta/2}$, so $\chi_u=e^{i\theta q}$. Let $k=(1,\chi)$ be the resulting invertible of the centre. Write $s_p$ for the scalar of the double crossing of $k$ with a simple $p$, and $E_{p,N}$ for the lowest eigenvalue of $D_N$ there, with value infinity if the sector is absent. This section does not require simplicity of the unit ground.

**Output PR62.3.** For every large even $N$,
$$
   s_p\ne1\ \Longrightarrow\ E_{p,N}\ge\tfrac12,\qquad
   E_{k,N}+E_{\bar k,N}\le\tfrac12\theta^2\|J\| .                    \tag{6}
$$
The tests address different sets of labels. The lower bound supplies no estimate on a nonunit zero that centralises $k$.

**⟨1⟩1.** On $K_{p,N}$, $e^{i\theta Q}=s_p\,1$.

**Proof.** The tensor $kp$ is simple. Its double crossing on underlying objects equals $\chi_{Fp}$ since $Fk=1$. The product on the strands is $\chi_{u^M}$, which acts on the Hom space by precomposition with $\chi_{Fp}$ by naturality. Use (5) of PR61 and integrality of $Q$ for the first bound of (6).

**⟨1⟩2.** In the common space of underlying maps from the unit, the generator for $k$ differs from the unit generator only by conjugation of the wrapped bond by $\chi_{u,0}$ on the first site.

**Proof.** With the bend of [A1 §1](../annulus-lattice.md#1-setting), the negative one-step shift uses the crossing $\chi_{\bar u}$ at its returning dual leg. Moving it through the cap uses $(\chi_{\bar u}\otimes\chi_u)R=R$ and puts $\chi_u^{-1}$ on the initial leg. The positive shift is therefore $\chi_{u,0}U$. Translate the last unwrapped pair by one to get the claimed wrap. The one-strand recut agrees after pairing with the PR61 seam by A1 item 3.

**⟨1⟩3.** Use the trial vector
$$
            \exp\left(-i\frac{\theta}{M}\sum_{j=0}^{M-1}j q_j\right)\Omega
$$
for $k$ and the opposite angle for $\bar k$. The sum of their scaled deficits equals $2N(1-\cos(\theta/M))\omega(\sum_i J_{i,i+1})$.

**Proof.** An exchange transferring one unit of charge to the next site has position-sum change $1$, or $1-M$ at the wrap. Thus the matrix entry after conjugating by the trial phases acquires $e^{i\theta/M}$ in the interior. At the wrap the extra $e^{i\theta}$ of step 2 gives the same answer. The reverse exchange takes the complex conjugate. Sum the two angles, leaving the diagonal terms unchanged.

**⟨1⟩QED.** Apply the Rayleigh bound and $1-\cos x\le x^2/2$ in step 3 with $M=2N$. Use step 1. The hypotheses on $\chi$ are extra. The construction of PR61 does not require them.

## 4. A graded trial with noninvertible particles

**Inputs.** Supply a unitary fusion category with the $SU(3)$ level-six fusion rules. Use the alcove, conjugation, triality and fundamental graph of Hammaoui, Schieber and Tahri [§3, (10)–(12), p. 5](https://arxiv.org/pdf/hep-th/0412102#page=6) and [§4.1, (18)–(22) and Fig. 1, pp. 7–8](https://arxiv.org/pdf/hep-th/0412102#page=8). Explicitly the labels $(a,b)$ have $a,b\ge0$, $a+b\le6$ and dual $(b,a)$. Multiplication by $x=(1,0)$ takes the sum of $(a+1,b),(a-1,b+1),(a,b-1)$ inside the alcove. The ring is commutative. These finite fusion data and the supplied unitary splitting and associator matrices suffice. No analytic input from a continuum $SU(3)$ theory is used.

**Output PR62.4.** Use PR61 with $V_0=x$, $V_1=(0,2)$ and the normalised basis sums in its §5. The strand is multiplicity-free with no common simple between the two orientations. Every self-dual generating site containing the unit in this category has dimension at least $1+2(1+2\cos(2\pi/9))>4$. In this example (6) gives a positive scaled lower bound in all punctures of nonzero triality, which exist and are noninvertible. The two opposite unit-underlying triality fluxes have bounded lowest scaled energies. The transfer in PR61 (3) changes both noninvertible labels.

**⟨1⟩1.** The site generates and the triality character of the category acts on all of $V$ by $\zeta=e^{2\pi i/3}$.

**Proof.** Each step of the fundamental graph raises $a-b$ by one modulo three. Every label occurs in a power of $x$ by adding first coordinates and changing the required number into second coordinates, or by generating with $x,\bar x$ since $\bar x\subset x^2$. Thus triality is additive on every fusion channel and its character defines a unitary tensor automorphism. The four strand labels are $(1,0),(0,2),(0,1),(2,0)$, all different. The site contains $x$ from $\bar x^2$ and $\bar x$ from $x^2$. Also both $x^2$ and $x(0,2)$ contain $\bar x$ by the graph, so the chosen $D_1$ of PR61 mixes different type pairs in this channel.

**⟨1⟩2.** Every label of nonzero triality has dimension at least $1+2\cos(2\pi/9)$.

> **⟨2⟩1.** For $t=\pi/9$ put $[m]=\sin(mt)/\sin t$. The dimension at $(a,b)$ equals $[A][B][C]/[2]$, where $(A,B,C)=(a+1,b+1,7-a-b)$.
>
> **Proof.** The three moves increase one coordinate by one while decreasing the cyclic predecessor by one. An inadmissible term has a zero sine factor. Divide the sum of the three products by the starting product. Expanding the sine additions cancels the linear cotangents and gives $3\cos^2 t-\sin^2 t=1+2\cos(2t)$, since $\cot(At)\cot(Bt)+\cot(Bt)\cot(Ct)+\cot(Ct)\cot(At)=1$ by $A+B+C=9$. The vector is positive, normalised at the unit, and is the dimension vector by Perron uniqueness. The directed graph is irreducible since powers contain all labels and their duals.
>
> **⟨2⟩QED.** The three corners, permutations of $(1,1,7)$, have triality zero. At other vertices each coordinate is between one and six. With their sum fixed at nine the convex polytope cut out by these bounds has vertices the permutations of $(1,2,6)$. Concavity of $\log\sin$ on $(0,\pi)$ bounds the dimension below by its value there, $[3]=1+2\cos(2t)$.

**⟨1⟩3.** A self-dual generator containing the unit obeys the stated bound. Nonzero-triality punctures exist and are noninvertible.

**Proof.** A generator has a nonzero-triality summand since neutral powers stay neutral. Self-duality requires the distinct dual as well. Use step 2 and add the unit. By [L3.1](../tube-paths.md#2-results) with seam and word both $x$, the path through the unit gives some puncture $p$ with $x\subset Fp$. As in §3 step 1 every $Fp$ for simple $p$ is homogeneous. If its triality is nonzero its dimension exceeds one by step 2.

**⟨1⟩QED.** Apply (6) with $\theta=4\pi/3$. The two labels of $V$ both have nonzero triality and disjoint dual orbits, so PR61.2 applies to the actual changes of types. This proves the claimed application. It leaves all neutral nonunit lower bounds open.

## 5. Controls and limits of the test

**Inputs.** On $M=2N$ spins with even $N$ put $q=\operatorname{diag}(1/2,-1/2)$ and take the heat sum of the exchange $|+-\rangle\langle-+|+|-+\rangle\langle+-|$. Use the definitions of $C(m)$ and $s_m$ in §1. This is a free hopping control, omitting the diagonal term of PR61. For a second system attach an independent frozen site $Y'$ in any nontrivial unitary fusion category, generating and containing the unit. On each whole cell use $Y'$ with the four spin multiplicities, and subtract $1-e$ from the heat generator there, with $e$ a projection onto a single unit summand. Retain the spin heat tensored with identity. Use the entropy $f_n(I)$ of [PR51.1](charged-order.md#1-two-windows-and-the-charge-between-them) on partitions with full support (F).

**Output PR62.5.** The free ring has $s_m\to |m|$ at fixed $m\ne0$, carried up to a vanishing norm by scaled energies tending to $2\pi|m|$. Adding the frozen factor retains this mode and gives a charged zero exactly, with $f_n(I)=\log\mathcal D$ for every such partition.

**⟨1⟩1.** In the sector with $p$ plus signs the hopping sum is the exterior-power one-body sum for nearest-neighbour hopping with boundary phase $(-1)^{p-1}$, and its maximum is $2\sin(\pi p/M)/\sin(\pi/M)$.

**Proof.** Map each configuration to the ordered wedge of occupied basis vectors as in [W11](../hopping.md). A wrapped move gives the compensating wedge sign $(-1)^{p-1}$, whereas an internal hop preserves order. The plane-wave energies are $2\cos(2\pi j/M)$ on the integer grid for odd $p$, the half-integer grid for even $p$. Fill $p$ consecutive modes centred at zero and sum their exponentials as a geometric progression. The empty and full cases give zero as well.

**⟨1⟩2.** The stated charge mode behaviour holds.

**Proof.** The unique maximising occupation has $p=M/2$ even and fills the half-integers strictly between $-M/4$ and $M/4$. For nonzero $m$ fixed and large $M$, $\widehat q(m)$ shifts one occupied mode by $m$ into an empty one, giving $|m|$ orthogonal particle-hole vectors of unit amplitude in modulus. The unscaled costs are differences of $2\cos$ within $O_m(1/M)$ of the two Fermi angles, each $4\pi|m|/M+O_m(M^{-2})$. Multiply by $N=M/2$. In the decomposition at the end of §1 the first coefficient tends to one, and the other is $O_m(1/M)$ multiplying a sum of at most $M$ orthogonal moves of unit modulus. This proves the limit.

**⟨1⟩3.** The product vacuum has the same response and $f_n(I)=\log\mathcal D$.

**Proof.** The unit ground is the product of the filled spin state and the frozen unit string. The charge modes act on the former alone, also across the wrap since spins have trivial categorical label. In formula (2) of PR51.1 all four charges are the unit. On the two windows the block density has the nonzero spectrum of the spin reduction, and the same is true on the two gaps. The two reductions have identical nonzero spectra by purity. This gives the stated value.

**⟨1⟩QED.** [PR51.6 step 6](charged-order.md#5-what-this-number-sees-and-what-it-misses) gives a nonunit puncture with a frozen copy of the ground, which tensors with the same spin ground. Combine steps 1–3. The controls compare the mode test alone. They require no assertion of a positive turn for the modified interaction.

**What remains.** Both ramp operators in §2 belong to the separate window algebras, on which the expectation of PR51 is the identity. The repeated **vacuum** bit tests the unit gap. The charged bridge probes a different algebra. The [PR15 hidden component](coexistence.md) can retain the original small-window charged order of a passing model by PR51.8, while failing preparation. [PR14](families.md) separately tests the common time scale. For PR61 the uniform unit gap, the heat bound, preparation, controlled charged order and the wave law are still open. Neither a large kinetic expectation nor (4) proves that a noninvertible particle can be transported at bounded scaled energy.
