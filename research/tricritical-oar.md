# Operator-algebraic renormalisation of the Fibonacci coset chain

*15 December 2026. T5. Written by GPT-6.2 Sol from a proof by GPT-6.3 Astra, with §5 by Astra and an independent audit by Opus 5.5. See the [proof check](reviews/tricritical-oar.md).*

**Question.** Does the engineered six-slot Fibonacci Hamiltonian give the tricritical Virasoro vacuum nets through a local operator-algebraic refinement, with the physical space selected by the lattice dynamics?

**Result.** A doubling wavelet on the full neutral Fibonacci rings gives a vacuum GNS representation of the inductive observable algebra. At positive times the heat converges in trace norm and selects a proper physical subspace. The local observables passing the two vacuum tests in §5 restrict there to the product of the two chiral Virasoro vacuum nets at $c=7/10$. General tower operators need not preserve that space.

## 1. Input

Let $Y=1\oplus\tau$ in the unitary Fibonacci category. There are six ordered $Y$ slots in one cell, so its object is $Y^{\otimes6}\cong\tau^{\otimes12}$. Use the actual neutral spaces $\mathscr K_n=\mathrm{Hom}(1,Y^{\otimes6n})$. In the ordered-position decomposition of [W11](hopping.md#2-results), the $p$th summand is $\Lambda^p(\mathbb C^n\otimes V)\otimes\mathrm{Hom}(1,\tau^{\otimes p})$, where $V$ is the six-dimensional multiplicity space of [T4](tricritical-fib.md#2-local-orbital-action-on-the-neutral-ring). A basis of $V$ labels the six ordered slots. The spin and colour bilinears are those specified by T4. Write $T_n=T_n^{\rm Fib}$ for its label map on even antiperiodic occupation labels $\mathcal H_{\rm NS}^+$. It uses the even dimer bend line $\chi_p^+$ and the stable window $|j|<n/8$, with $j$ measured from either Fermi point in the momentum grid. For large $n$ its initial projections $P_n=T_n^*T_n$ are increasing and exhaust $\mathcal H_{\rm NS}^+$.

Either the original fusion penalty or the [fixed-strength three-slot interaction](tricritical-short.md) can be used. The spectral input is the full neutral trace-norm limit (9) of [T4 §6](tricritical-fib.md#6-spectrum-ground-state-and-local-stresses) for the engineered $K_n^{\rm Fib}\ge0$. This limit uses the physical label space $\mathcal H_{\rm phys}\subset\mathcal H_{\rm NS}^+$ and the free label energy $D$ restricted to it. The local input is the T4 lift of [T3](tricritical-stress.md#inputs-and-result). For each real smooth coset smearing with the appropriate reflected spatial support in a compact subarc, it gives local unitaries $A_n$ with
$$
\|(A_nT_n-T_n A)\xi\|+\|(A_n^*T_n-T_n A^*)\xi\|\longrightarrow0
\qquad(\xi\in\mathcal H_{\rm phys}).
$$
Here $A$ is the corresponding stress exponential. By [T1](tricritical-currents.md#4-energy-bounds-integration-and-locality), these generate the Haag-dual net $\mathcal B(I)=\mathcal A_{\mathrm{Vir},7/10}(-I)\bar\otimes\mathcal A_{\mathrm{Vir},7/10}(I)$ on $\mathcal H_{\rm phys}$, and $D$ generates time translation. Its vacuum $\Omega_0$ is the NS sea and its first positive energy is $2$.

## 2. A local doubling on the full neutral ring

Take $n=4a$ and double the number of cells. In each group of eight fine cells retain the first four, designate the next two as filled and the final two as vacant. Place the new cells initially in the all-vacant state. The retained order agrees with the merged layout of [W42](variable-bank.md#1-setting). The two filled cells supply twelve occupied slots per group, six neutral cups on the ordered word. We first construct the word layer and then apply the orbital bank.

**Word layer.** Let $R=\lceil(\log n)^2\rceil$ for this wavelet section, independently of the interaction radius $R_n$ in T2. Partition the $a$ groups into consecutive blocks of widths $w\in[R,2R]$, starting at the cut. In a block with $m$ old particles let $I_b$ insert $6w$ cups after label $b$. For $m\ge 2k+1$, $k=\lfloor R/16\rfloor$, use
$$
I_{2k}E+I_{2k+1}(1-E),
$$
where $E$ tests the first $2k$ labels for a product of $k$ cups. Use $I_0$ on sparser blocks. Both insertions leave the tested labels intact, so the two branches remain orthogonal and the map is an isometry. Acting separately on each old configuration produces an isometric site morphism $d$ whose output has the designated details occupied. Its range is orthogonal to that of vacancy insertion $v$. The arc unitary $dv^*+vd^*+1-vv^*-dd^*$ therefore implements $d$ after vacancy insertion. This is the [W20](dimer-bank.md#2-results) control, with the number of inserted cups changed to $6w$.

For either underlying cup pattern, the aligned test acts exactly. On the other pattern its projection has norm $d_\tau^{-k}$ by the W20 cap calculation, where $d_\tau$ is the quantum dimension of $\tau$. The corresponding ideal cut inserts between complete dimers, including for a word that wraps around the reference cut. This is the exact bend-naturality identity in [W55 §2](cluster-bank.md#2-inserting-a-complete-cluster) with $q=2$. Earlier ideal insertions add an even number of labels, so the pattern tested in the next block keeps the same parity. On configurations with enough labels in every block, telescoping costs at most $2d_\tau^{-k}$ per block for each cup pattern. Replacing the sum of those two words by normalised $\chi_{p+3n}^+$ adds $O(e^{-cp})$ from the dimer overlap.

On the entire stable NS orbital span all six flavours fill every mode with $|\kappa|\le\pi/8$. Let $B$ be the old physical slots of a block. The trace of its slot projection on the common filled space is at least $|B|/9$, since each flavour has at least $n/9$ such plane waves and each has probability $1/n$ on a slot of its flavour. Applying the [W20](dimer-bank.md#3-proofs) Gram-determinant estimate to $e^{-N_B}$ bounds the probability $N_B\le2k$ by $\exp(2k-(1-e^{-1})|B|/9)$. Since $|B|=24w$, this is $O(e^{-cR})$. Take a union bound over blocks and its square root in the vector norm. The actual and ideal occupancy images retain distinct configurations, so this estimate applies in operator norm on the whole stable span, including superpositions. Every stable word also has $p\ge6n/9$. Thus the word layer agrees to $O_A(n^{-A})$ for each $A>0$ with appending the filled detail wedge and replacing $\chi_p^+$ by $\chi_{p+3n}^+$. Moving a full filled cell past the retained orbital labels incurs no exterior sign because its degree is six.

**Orbital layers.** Use the ratio-two balanced scalar bank of [W42](variable-bank.md#2-results) and [W45](variable-routes.md#1-two-choices-on-the-vacant-stream) on cell coordinates, tensored with $1_V$. On the AP fibre the exact bank transports the coarse sea and filled details to the fine sea in each of the six flavours. It sends each stable orbital at $\varepsilon n/4+j$ to the corresponding orbital at $\varepsilon(2n)/4+j$ with coefficient one, by W42 item 3. Let $c_n$ be its determinant on the occupied transport relative to the reference wedges and the fixed filled-detail order. It has modulus one and is the same phase on every stable excitation, since exterior powers intertwine the ordered creation and annihilation words once the one-particle orbitals have been routed. This argument uses the one surviving AP twist and does not compare the NS and periodic phases.

The index-zero bank admits the two [W43](variable-circuit.md#2-results) layers with error $O_A(n^{-A})$ for every $A$, using Gevrey order strictly between one and two. Tensoring the layers with $1_V$ keeps the one-particle error and gives blocks of $O((\log n)^2)$ whole cells. Lift each gate on its consecutive slots by the ordered minors of [W10](anyon-bank.md#2-results). At the seam rotate the physical gate by cell translation, which is the sixth power of the slot translation. By W11 this agrees on the bend block of seam factor $\gamma$ with exterior powers of the cell fibre at $\bar\gamma$ tensored with $1_V$. In particular the ideal inserted word is still in the AP block. The exterior norm defect is at most $12n$ times the scalar defect. The physical unitary on the full space preserves the error of the word layer, whether or not its erroneous component remains in the AP block. The resulting exact isometry $V_n\colon\mathscr K_n\to\mathscr K_{2n}$ satisfies
$$
\|V_nT_n-c_nT_{2n}P_n\|=O_A(n^{-A}) \qquad(A>0). \tag{1}
$$

## 3. The vacuum representation and the heat projection

Give $Y$ the lift to the centre supplied by the Fibonacci braiding, with the unit summand as central vacancy. By [W18](periodic-bank.md#2-results) the vacancy insertion followed by these arc layers defines a unital injective $*$-homomorphism of natural-family algebras $\alpha_{2n,n}\colon\mathfrak A_n\to\mathfrak A_{2n}$, intertwining $V_n$ in the neutral component. These are embeddings of the full algebras over punctures. We use only their neutral representations to form the Hilbert space limit. Their proper arc hull and the three layers cost $O((\log n)^2/n)$ in angle per side, since the retained coordinates differ from the doubled coordinates by a bounded number of fine slots. This bound sums to the same order over the later stages of a doubling tower. In particular compactly supported arc operators at sufficiently fine stages have all later lifts in any prescribed slightly larger proper arc.

Along $n=2^j n_0$, fix unit phases $\lambda_n$ with $\lambda_{2n}=\lambda_n c_n$. If $J_n$ are the canonical maps into the Hilbert direct limit $\mathcal K$, (1) and $P_n\uparrow1$ give an isometry
$$
W_{\rm NS}=\operatorname{s-lim}_n J_n\lambda_nT_n
\colon\mathcal H_{\rm NS}^+\longrightarrow\mathcal K .
$$
Indeed telescope first on $P_N\mathcal H_{\rm NS}^+$ using summability, then extend by contractivity. Write $W=W_{\rm NS}|_{\mathcal H_{\rm phys}}$ and $\Omega=W\Omega_0$. The neutral stage actions give a representation $\pi$ of the C$^*$-inductive limit by intertwining. It is irreducible. If $S$ commutes with the limit algebra, $J_n^* S J_n$ commutes with the neutral component $B(\mathscr K_n)$ because the stage range reduces the stage action. Thus every such compression is scalar. The scalars agree on the nested stages and their ranges have dense union, so $S$ is scalar. In particular $\Omega$ is cyclic.

Let $D_{\rm phys}=D|_{\mathcal H_{\rm phys}}$. The strong label limit transfers (9) to
$$
\left\|J_ne^{-tK_n^{\rm Fib}}J_n^*-We^{-tD_{\rm phys}}W^*\right\|_1\longrightarrow0
\qquad(t>0). \tag{2}
$$
For this transfer, truncate the trace-class limiting heat by a finite spectral sum. Strong convergence transfers each finite-rank term in trace norm, and both label maps are contractions, so the trace-class tail bounds the remaining error. The phases cancel in (2). The largest eigenvalue of the right-hand heat is the isolated simple eigenvalue one. Operator-norm convergence of the heat implies convergence of the corresponding rank-one projections, by continuous spectral cutoffs across its gap. The lattice ground is therefore unique at all large stages, its scaled energy $e_n$ tends to zero, and actual normalised lattice ground vectors can be phased so their $J_n$-images converge to $\Omega$. Writing $\widetilde K_n=K_n^{\rm Fib}-e_n$, (2) also holds for $\widetilde K_n$ since $e^{te_n}\to1$. For any fixed stage observable, lift it along the doubling tower. Its expectation in the actual lattice ground states tends to the vector state of $\Omega$, by the intertwining identity and norm convergence of the embedded grounds. Cyclicity makes $(\pi,\mathcal K,\Omega)$ the GNS representation of this full inductive-limit state.

The support projection of the limiting heat at any $t>0$ is $P=WW^*$. This characterises the physical Hilbert space inside the vacuum representation directly from the heat. It is a proper subspace of infinite codimension, since $W_{\rm NS}$ is isometric on the full even NS space and infinitely many orthogonal even labels with nonzero branch charges are excluded by the current constraints of T1. The positive-time heat limit tends strongly to $P$ as $t\downarrow0$, while $J_nJ_n^*\to1$ strongly at the lattice time zero.

For real physical times $s$, the operators $J_ne^{is\widetilde K_n}J_n^*$ converge strongly to $We^{isD_{\rm phys}}W^*$ on $P\mathcal K$, uniformly for $s$ in compact intervals. To see this from (2) at $t=1$, choose a continuous cutoff $\chi_\delta$ on $[0,1]$ which vanishes near zero, is one above $\delta$, and lies between zero and one. Apply continuous functional calculus to $x\mapsto\chi_\delta(x)x^{-is}$ extended by zero at zero. This family for bounded $s$ is compact in uniform norm, so its values on the lattice and limiting heat converge in operator norm uniformly there. The discarded lattice term on a vector $\xi\in P\mathcal K$ has norm at most $\|(J_nJ_n^*-\chi_\delta(J_ne^{-\widetilde K_n}J_n^*))\xi\|$. Its limit tends to zero with $\delta$, since on $P\mathcal K$ the limiting heat has no kernel. The continuum discarded term is bounded in the same way.

For integers $r_n$ with $2\pi r_n/n\to x$, the embedded powers of cell translation converge strongly on the same subspace to the T1 rotation $We^{ix(D^--D^+)}W^*$. T4 §6 gives the exact physical label phase since the reference contributes zero momentum and each branch charge vanishes. Use this formula on fixed finite-grade physical vectors, the strong limit of $J_n\lambda_n T_n$ and the uniform unitary norm bound.

## 4. Local algebras on the surviving space

Let $\mathcal M(I)$ be generated in $\pi$ by stage arc observables whose later lifts stay in a compact subarc of $I$. Disjoint such arcs commute after lifting to a common stage. The intrinsic local algebra on the physical Hilbert space is the restriction of $\mathcal M(I)\cap\{P\}'$ to $P\mathcal K$. In fact
$$
W^*\mathcal M(I)W
=W^*\big(\mathcal M(I)\cap\{P\}'\big)W
=\mathcal B(I). \tag{3}
$$

For the lower inclusion, each T3 stress exponential with compact support in $I$ has local representatives in T4. Take their natural-family representatives of norm one, using the local morphism itself or the norm-preserving lift from the finite arc algebra modulo its neutral kernel. Their shrinking support and the summed tower collars put them in $\mathcal M(I)$ at all large starting stages. By the label limits for the unitaries and their adjoints, and $J_n\lambda_n T_n|_{\mathcal H_{\rm phys}}\to W$, a weak cluster point $X$ satisfies $XW=WA$ and $X^*W=WA^*$. Thus it reduces $P\mathcal K$. The image of this reducing algebra under restriction to $P\mathcal K$ is a von Neumann algebra, since restriction is a normal $*$-representation. It contains the generating stress exponentials of $\mathcal B(I)$.

For the upper inclusion, take reducing representatives of $\mathcal B(I')$ from the same lower inclusion for the complementary arc. They commute with every $X\in\mathcal M(I)$ and with $P$. Thus their compressions commute with $W^*XW$, including when $X$ itself fails to reduce $P\mathcal K$. Haag duality from T1 places $W^*XW$ in $\mathcal B(I')'=\mathcal B(I)$, proving (3).

The right and left time-zero factors in (3), together with the time and space transformations of their T1 vacuum representations, give the two chiral factors on the cylinder.

## 5. Selecting the observables by a vacuum test

**Corollary.** Write $H(t)$ for the limit in (2), after subtraction of the lattice ground energy. For $X\in\mathcal M(I)$,
$$
[X,P]=0\quad\Longleftrightarrow\quad
\lim_{t\downarrow0}\|H(t)Y\Omega-Y\Omega\|=0\quad(Y=X,X^*).
$$
Equivalently one can test just the two real numbers $\langle Y\Omega,H(t)Y\Omega\rangle$ against $\|Y\Omega\|^2$. The vacuum GNS representation of the net of observables passing these tests is the entire product vacuum representation in (3).

*Proof.* The heat tends strongly to $P$. The tests therefore mean $X\Omega,X^*\Omega\in P\mathcal K$. The forward implication uses $P\Omega=\Omega$. For the converse let $Z\in\mathcal M(I')\cap\{P\}'$. By locality and reduction, $(1-P)YZ\Omega=Z(1-P)Y\Omega=0$ for both $Y=X,X^*$. The vectors $Z\Omega$ span a dense subspace of $P\mathcal K$ by (3) on $I'$ and cyclicity of the complementary chiral vacuum algebras. Thus $X$ and its adjoint preserve that subspace. The restrictions of the tested algebras to $P\mathcal K$ act cyclically there by (3), proving the GNS assertion. We have used no separation property of the vacuum on the larger tower. $\square$

For comparison with individual lattice measurements, let $X_n$ be any uniformly bounded representatives converging on physical labels together with their adjoints, as in §1. Then $J_n X_n J_n^* W\to W X$ strongly, where $X$ is their physical limit. This follows by replacing $W$ on each vector by $J_n\lambda_nT_n$ and using uniform boundedness. Conjugating these representatives by the finite time evolution gives the same assertion with $X$ replaced by $e^{isD_{\rm phys}}X e^{-isD_{\rm phys}}$ by §3. These limits test actual motions of physical operators.

## Scope

The construction uses the full neutral Fibonacci ring with the local hopping, current penalty and fusion penalty of T4. We use logarithmic support in sites and size-dependent interaction coefficients. Even before rescaling, the current interaction need not have uniformly bounded couplings. The vacuum test is on the weakly closed tower algebras. The identification is the tricritical product vacuum net. Identification of the fixed-range nearest-neighbour golden chain, construction of the nonvacuum fields in a full diagonal modular invariant and the Haagerup case remain open here. The full vacuum GNS space is larger than the space on which the limiting CFT dynamics is obtained.
